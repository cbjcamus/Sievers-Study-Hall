#!/usr/bin/env python3
"""
One-time SQLite data migration: remap global CSV question Nr -> per-exercise 1-based Nr.

Migrates:
  - user_exercise_state.state["correct_nrs"] (and legacy "correct_ids")
  - user_exercise_state.state["incorrect"] keys
  - bookmarks.question_id (where NOT NULL)

Automatically skips:
  - Exercises whose Nr was already 1-based per exercise via pre_processing._unpivot_persons()
    (praesens input, praeteritum ex 1, imperativ input, konjunktiv_I input, konjunktiv_II input).
  - Rows belonging to unknown/retired unit slugs or exercises not in current CSVs.

Safe by default: runs in DRY-RUN mode unless --apply is passed, creates a timestamped
SQLite backup before modifying, executes in a single transaction, and records a marker in
`_data_migrations` to prevent accidental double-migration.

Usage:
  .venv/bin/python scripts/migrate_nr_per_exercise.py --db instance/dev.db
  .venv/bin/python scripts/migrate_nr_per_exercise.py --db instance/dev.db --apply
"""

from __future__ import annotations

import argparse
import json
import shutil
import sqlite3
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from data.data_processing.exercises import is_exercise_input  # noqa: E402
from data.data_processing.paths import DATA_PATH  # noqa: E402
from data.data_processing.units import Unit  # noqa: E402

MIGRATION_NAME = "nr_per_exercise_v1"


def is_already_per_exercise_unpivoted(unit: str, exercise: int) -> bool:
    """Return True for (unit, exercise) pairs whose Nr was already reset to 1..N by pre_processing._unpivot_persons."""
    if unit == Unit.praesens and is_exercise_input(unit, exercise):
        return True
    if unit == Unit.praeteritum and exercise == 1:
        return True
    if unit == Unit.imperativ and is_exercise_input(unit, exercise):
        return True
    if unit == Unit.konjunktiv_II and is_exercise_input(unit, exercise):
        return True
    if unit == Unit.konjunktiv_I and is_exercise_input(unit, exercise):
        return True
    return False


def build_nr_mapping(
    data_paths: dict[Unit, str] | None = None,
) -> tuple[dict[tuple[str, int], dict[int, int]], set[tuple[str, int]]]:
    """
    Build the exact row-by-row mapping from legacy global CSV Nr to per-exercise 1-based Nr.

    Returns:
        mapping: {(unit_str, exercise_int): {old_global_nr: new_per_exercise_nr}}
        skip_exercises: {(unit_str, exercise_int)} already using 1-based per-exercise Nr via unpivoting
    """
    paths = data_paths if data_paths is not None else DATA_PATH
    mapping: dict[tuple[str, int], dict[int, int]] = {}
    skip_exercises: set[tuple[str, int]] = set()

    for unit, csv_path in paths.items():
        unit_str = str(unit)
        df = pd.read_csv(csv_path, keep_default_na=False)
        if "exercise" not in df.columns or df.empty:
            continue

        old_nrs = range(1, len(df) + 1)
        new_nrs = (df.groupby("exercise", sort=False).cumcount() + 1).tolist()
        exercises = df["exercise"].tolist()

        for raw_ex, old_nr, new_nr in zip(exercises, old_nrs, new_nrs):
            try:
                ex_int = int(raw_ex)
            except (TypeError, ValueError):
                continue

            key = (unit_str, ex_int)
            if is_already_per_exercise_unpivoted(unit_str, ex_int):
                skip_exercises.add(key)
                continue

            mapping.setdefault(key, {})[int(old_nr)] = int(new_nr)

    return mapping, skip_exercises


@dataclass
class MigrationReport:
    db_path: str
    applied: bool
    backup_path: str | None = None
    already_migrated_at: str | None = None

    states_total: int = 0
    states_updated: int = 0
    states_unchanged: int = 0
    states_skipped_unpivoted: int = 0
    states_skipped_unknown: int = 0
    dropped_stale_correct: int = 0
    dropped_stale_incorrect: int = 0

    bookmarks_with_qid: int = 0
    bookmarks_updated: int = 0
    bookmarks_unchanged: int = 0
    bookmarks_cleared_stale: int = 0
    bookmarks_skipped_unpivoted: int = 0
    bookmarks_skipped_unknown: int = 0

    unknown_units: set[str] = field(default_factory=set)
    unknown_exercises: set[tuple[str, int]] = field(default_factory=set)
    samples: list[str] = field(default_factory=list)


def _remap_nr_list(raw_list: list, nr_map: dict[int, int]) -> tuple[list[int], int]:
    mapped: set[int] = set()
    dropped = 0
    for item in raw_list:
        try:
            old_nr = int(item)
        except (TypeError, ValueError):
            dropped += 1
            continue
        new_nr = nr_map.get(old_nr)
        if new_nr is None:
            dropped += 1
        else:
            mapped.add(new_nr)
    return sorted(mapped), dropped


def _remap_incorrect_dict(raw_incorrect: dict, nr_map: dict[int, int]) -> tuple[dict, int]:
    remapped: dict[str, object] = {}
    dropped = 0
    for key, value in raw_incorrect.items():
        try:
            old_nr = int(key)
        except (TypeError, ValueError):
            dropped += 1
            continue
        new_nr = nr_map.get(old_nr)
        if new_nr is None:
            dropped += 1
        else:
            remapped[str(new_nr)] = value
    return remapped, dropped


def _check_already_migrated(cur: sqlite3.Cursor) -> str | None:
    has_table = cur.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='_data_migrations'"
    ).fetchone()
    if not has_table:
        return None
    row = cur.execute(
        "SELECT applied_at FROM _data_migrations WHERE name = ?",
        (MIGRATION_NAME,),
    ).fetchone()
    return row[0] if row else None


def migrate_database(
    db_path: str | Path,
    *,
    apply: bool = False,
    backup: bool = True,
    force: bool = False,
    data_paths: dict[Unit, str] | None = None,
    max_samples: int = 12,
) -> MigrationReport:
    """
    Migrate stored global question Nr values in `db_path` to per-exercise 1-based Nr values.

    Runs in dry-run mode unless `apply=True`.
    """
    db_file = Path(db_path)
    if not db_file.is_file():
        raise FileNotFoundError(f"Database file not found: {db_file}")

    report = MigrationReport(db_path=str(db_file), applied=apply)
    mapping, skip_exercises = build_nr_mapping(data_paths=data_paths)
    known_units = {str(u) for u in (data_paths if data_paths is not None else DATA_PATH)}

    conn = sqlite3.connect(str(db_file))
    try:
        cur = conn.cursor()
        applied_at = _check_already_migrated(cur)
        if applied_at and not force:
            report.already_migrated_at = applied_at
            report.applied = False
            return report

        tables = {
            r[0]
            for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        }

        state_updates: list[tuple[str, int]] = []
        if "user_exercise_state" in tables:
            rows = cur.execute(
                "SELECT id, unit, exercise, state FROM user_exercise_state ORDER BY id"
            ).fetchall()
            report.states_total = len(rows)

            for row_id, unit, exercise, raw_state in rows:
                try:
                    ex_int = int(exercise)
                except (TypeError, ValueError):
                    report.states_skipped_unknown += 1
                    report.unknown_units.add(str(unit))
                    continue

                key = (str(unit), ex_int)
                if key in skip_exercises:
                    report.states_skipped_unpivoted += 1
                    continue

                nr_map = mapping.get(key)
                if nr_map is None:
                    report.states_skipped_unknown += 1
                    if str(unit) not in known_units:
                        report.unknown_units.add(str(unit))
                    else:
                        report.unknown_exercises.add(key)
                    continue

                if isinstance(raw_state, str):
                    state = json.loads(raw_state) if raw_state else {}
                elif isinstance(raw_state, dict):
                    state = dict(raw_state)
                else:
                    state = {}

                if not isinstance(state, dict):
                    report.states_unchanged += 1
                    continue

                new_state = dict(state)

                if "correct_nrs" in state and isinstance(state["correct_nrs"], list):
                    remapped_nrs, dropped = _remap_nr_list(state["correct_nrs"], nr_map)
                    new_state["correct_nrs"] = remapped_nrs
                    report.dropped_stale_correct += dropped

                if "correct_ids" in state and isinstance(state["correct_ids"], list):
                    remapped_ids, dropped = _remap_nr_list(state["correct_ids"], nr_map)
                    new_state["correct_ids"] = remapped_ids
                    report.dropped_stale_correct += dropped

                if "incorrect" in state and isinstance(state["incorrect"], dict):
                    remapped_inc, dropped = _remap_incorrect_dict(state["incorrect"], nr_map)
                    new_state["incorrect"] = remapped_inc
                    report.dropped_stale_incorrect += dropped

                if new_state != state:
                    report.states_updated += 1
                    state_updates.append((json.dumps(new_state, ensure_ascii=False), row_id))
                    if len(report.samples) < max_samples:
                        old_c = state.get("correct_nrs", [])[:5]
                        new_c = new_state.get("correct_nrs", [])[:5]
                        old_i = list((state.get("incorrect") or {}).keys())[:5]
                        new_i = list((new_state.get("incorrect") or {}).keys())[:5]
                        report.samples.append(
                            f"state#{row_id} ({unit} ex {ex_int}): "
                            f"correct {old_c} -> {new_c} | incorrect {old_i} -> {new_i}"
                        )
                else:
                    report.states_unchanged += 1

        bookmark_updates: list[tuple[int | None, int]] = []
        if "bookmarks" in tables:
            bm_cols = {r[1] for r in cur.execute("PRAGMA table_info(bookmarks)").fetchall()}
            if "question_id" in bm_cols:
                bm_rows = cur.execute(
                    "SELECT id, unit, exercise, question_id FROM bookmarks "
                    "WHERE question_id IS NOT NULL ORDER BY id"
                ).fetchall()
                report.bookmarks_with_qid = len(bm_rows)

                for bm_id, unit, exercise, qid in bm_rows:
                    try:
                        ex_int = int(exercise)
                        old_qid = int(qid)
                    except (TypeError, ValueError):
                        report.bookmarks_skipped_unknown += 1
                        continue

                    key = (str(unit), ex_int)
                    if key in skip_exercises:
                        report.bookmarks_skipped_unpivoted += 1
                        continue

                    nr_map = mapping.get(key)
                    if nr_map is None:
                        report.bookmarks_skipped_unknown += 1
                        if str(unit) not in known_units:
                            report.unknown_units.add(str(unit))
                        else:
                            report.unknown_exercises.add(key)
                        continue

                    new_qid = nr_map.get(old_qid)
                    if new_qid is None:
                        report.bookmarks_cleared_stale += 1
                        bookmark_updates.append((None, bm_id))
                    elif new_qid != old_qid:
                        report.bookmarks_updated += 1
                        bookmark_updates.append((new_qid, bm_id))
                        if len(report.samples) < max_samples:
                            report.samples.append(
                                f"bookmark#{bm_id} ({unit} ex {ex_int}): question_id {old_qid} -> {new_qid}"
                            )
                    else:
                        report.bookmarks_unchanged += 1

        if not apply:
            return report

        if backup:
            ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            backup_file = db_file.with_name(f"{db_file.stem}.pre_nr_migration_{ts}{db_file.suffix}")
            shutil.copy2(db_file, backup_file)
            report.backup_path = str(backup_file)

        cur.execute("BEGIN")
        try:
            if state_updates:
                cur.executemany(
                    "UPDATE user_exercise_state SET state = ? WHERE id = ?",
                    state_updates,
                )
            if bookmark_updates:
                cur.executemany(
                    "UPDATE bookmarks SET question_id = ? WHERE id = ?",
                    bookmark_updates,
                )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS _data_migrations (
                    name TEXT PRIMARY KEY,
                    applied_at TEXT NOT NULL
                )
                """
            )
            cur.execute(
                "INSERT OR REPLACE INTO _data_migrations (name, applied_at) VALUES (?, ?)",
                (MIGRATION_NAME, datetime.now(timezone.utc).isoformat()),
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
    finally:
        conn.close()

    return report


def _print_report(report: MigrationReport) -> None:
    if report.already_migrated_at:
        print(
            f"[SKIPPED] Migration '{MIGRATION_NAME}' was already applied to {report.db_path} "
            f"at {report.already_migrated_at}. Pass --force to re-run."
        )
        return

    mode = "APPLIED" if report.applied else "DRY RUN (pass --apply to write changes)"
    print(f"=== {MIGRATION_NAME}: {mode} ===")
    print(f"Database: {report.db_path}")
    if report.backup_path:
        print(f"Backup:   {report.backup_path}")
    print(
        f"user_exercise_state: total={report.states_total}, "
        f"updated={report.states_updated}, unchanged={report.states_unchanged}, "
        f"skipped_unpivoted={report.states_skipped_unpivoted}, "
        f"skipped_unknown={report.states_skipped_unknown}"
    )
    print(
        f"  dropped stale Nrs: correct={report.dropped_stale_correct}, "
        f"incorrect={report.dropped_stale_incorrect}"
    )
    print(
        f"bookmarks (with question_id): total={report.bookmarks_with_qid}, "
        f"updated={report.bookmarks_updated}, unchanged={report.bookmarks_unchanged}, "
        f"cleared_stale={report.bookmarks_cleared_stale}, "
        f"skipped_unpivoted={report.bookmarks_skipped_unpivoted}, "
        f"skipped_unknown={report.bookmarks_skipped_unknown}"
    )
    if report.unknown_units:
        print(f"Skipped unknown/retired units: {sorted(report.unknown_units)}")
    if report.unknown_exercises:
        formatted_ex = [f"{u} ex {e}" for u, e in sorted(report.unknown_exercises)]
        print(f"Skipped non-existent exercises in known units: {formatted_ex}")
    if report.samples:
        print("Sample transitions:")
        for line in report.samples:
            print(f"  - {line}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Migrate SQLite DB question Nr values from global CSV row index to per-exercise 1-based Nr."
    )
    parser.add_argument("--db", required=True, help="Path to SQLite database file (e.g. instance/dev.db)")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write changes to the database (default is dry-run).",
    )
    parser.add_argument(
        "--no-backup",
        action="store_true",
        help="Skip creating a timestamped backup file before applying.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Run even if _data_migrations already records this migration.",
    )
    args = parser.parse_args(argv)

    report = migrate_database(
        args.db,
        apply=args.apply,
        backup=not args.no_backup,
        force=args.force,
    )
    _print_report(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
