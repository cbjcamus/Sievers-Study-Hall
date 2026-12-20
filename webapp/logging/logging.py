import csv
import io
import os
import re
from datetime import datetime
from pathlib import Path

from flask import current_app, has_app_context, has_request_context, request, session

from data.data_processing.exercises import (
    get_category_from_exercise,
    get_level_from_exercise,
    get_subcategory_from_exercise,
)
from users.users.settings import (
    are_options_in_word_order_exercises_hidden,
    are_special_characters_enabled,
    get_theme,
    is_feedback_enabled,
    is_instruction_page_enabled,
    is_mix_isolation_exercises_enabled,
    is_mix_short_writing_exercises_enabled,
)
from webapp.i18n import get_language

LOGS_DIR = str(Path(__file__).resolve().parents[2] / "logs")
EXERCISE_COMPLETED_FILENAME = "exercise_completed.csv"
NEW_SIGNUP_FILENAME = "new_signups.csv"
QUESTION_FLAGGED_FILENAME = "question_flagged.csv"
PROGRESS_DELETED_FILENAME = "progress_deleted_from_session.csv"
PROMPT_USAGE_FILENAME = "prompt_usage.csv"

EXERCISE_COMPLETED_PATH = os.path.join(LOGS_DIR, EXERCISE_COMPLETED_FILENAME)
NEW_SIGNUP_PATH = os.path.join(LOGS_DIR, NEW_SIGNUP_FILENAME)
QUESTION_FLAGGED_PATH = os.path.join(LOGS_DIR, QUESTION_FLAGGED_FILENAME)
PROGRESS_DELETED_PATH = os.path.join(LOGS_DIR, PROGRESS_DELETED_FILENAME)
PROMPT_USAGE_PATH = os.path.join(LOGS_DIR, PROMPT_USAGE_FILENAME)

_TAIL_CHUNK_BYTES = 4096


def _resolve_log_path(filename: str) -> str | None:
    """Resolve the target log CSV path, or None to skip disk logging during tests."""
    if has_app_context():
        configured_dir = current_app.config.get("LOGS_DIR")
        if configured_dir:
            return os.path.join(str(configured_dir), filename)
        if current_app.config.get("TESTING"):
            return None
    return os.path.join(LOGS_DIR, filename)


def _get_client_ip() -> str:
    if not has_request_context():
        return ""
    forwarded_for = request.headers.get("X-Forwarded-For") or request.remote_addr or ""
    return forwarded_for.split(",")[0].strip()


def _format_csv_row(values: list) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, delimiter=";", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    writer.writerow(values)
    return buffer.getvalue()


def _file_needs_leading_newline(path: str) -> bool:
    """Return True if an existing non-empty file does not end with a newline."""
    if not os.path.isfile(path):
        return False
    size = os.path.getsize(path)
    if size == 0:
        return False
    with open(path, "rb") as fh:
        fh.seek(-1, os.SEEK_END)
        return fh.read(1) != b"\n"


def _append_csv_row(filename: str, headers: list[str], row_builder) -> None:
    path = _resolve_log_path(filename)
    if path is None:
        return

    create_folder(os.path.dirname(path))
    create_file(path, _format_csv_row(headers))
    next_nr = get_next_number(path)
    row = row_builder(next_nr, datetime.now())
    needs_newline = _file_needs_leading_newline(path)

    with open(path, "a", encoding="utf-8") as filepath:
        if needs_newline:
            filepath.write("\n")
        filepath.write(_format_csv_row(row))


def log_exercise_completed(unit, exercise, score, email=None):
    """Log the completion of an exercise with metadata to exercise_completed.csv."""
    level = get_level_from_exercise(unit, exercise)
    category = get_category_from_exercise(unit, exercise)
    subcategory = get_subcategory_from_exercise(unit, exercise)
    user_ip = _get_client_ip()
    language = get_language(request, session) if has_request_context() else "english"
    feedback = is_feedback_enabled()
    theme = get_theme()
    special_characters = are_special_characters_enabled()
    instruction_page = is_instruction_page_enabled()
    hide_options_word_order = are_options_in_word_order_exercises_hidden()
    mix_isolation = is_mix_isolation_exercises_enabled()
    mix_short_writing = is_mix_short_writing_exercises_enabled()

    _append_csv_row(
        EXERCISE_COMPLETED_FILENAME,
        [
            "Nr",
            "email",
            "IP",
            "date",
            "unit",
            "exercise",
            "level",
            "category",
            "subcategory",
            "score",
            "language",
            "feedback-enabled",
            "theme",
            "special_characters_enabled",
            "instruction_page_enabled",
            "hide_options_word_order",
            "mix_isolation_exercises",
            "mix_short_writing_exercises",
        ],
        lambda nr, now: [
            nr,
            email,
            user_ip,
            now,
            unit,
            exercise,
            level,
            category,
            subcategory,
            score,
            language,
            feedback,
            theme,
            special_characters,
            instruction_page,
            hide_options_word_order,
            mix_isolation,
            mix_short_writing,
        ],
    )


def log_new_signup(user):
    """Log a new user signup to new_signups.csv."""
    _append_csv_row(
        NEW_SIGNUP_FILENAME,
        ["Nr", "date", "ID", "email"],
        lambda nr, now: [nr, now, user.id, user.email],
    )


def log_question_flagged(
    unit,
    exercise,
    feedback_message,
    user_answer,
    result,
    reason,
    email=None,
    question_id=None,
):
    """Log a flagged question with review metadata to question_flagged.csv."""
    user_ip = _get_client_ip()
    language = get_language(request, session) if has_request_context() else "english"

    result = format_entry(result)
    feedback_message = format_entry(feedback_message)
    user_answer = format_entry(user_answer)
    reason = format_entry(reason)

    _append_csv_row(
        QUESTION_FLAGGED_FILENAME,
        [
            "Nr",
            "email",
            "IP",
            "date",
            "unit",
            "exercise",
            "question_id",
            "language",
            "result",
            "feedback_message",
            "user_answer",
            "reason",
        ],
        lambda nr, now: [
            nr,
            email,
            user_ip,
            now,
            unit,
            exercise,
            question_id,
            language,
            result,
            feedback_message,
            user_answer,
            reason,
        ],
    )


def log_progress_deleted_from_session(unit, exercise):
    """Log deleted session progress to progress_deleted_from_session.csv."""
    user_ip = _get_client_ip()
    _append_csv_row(
        PROGRESS_DELETED_FILENAME,
        ["Nr", "IP", "date", "unit", "exercise"],
        lambda nr, now: [nr, user_ip, now, unit, exercise],
    )


def log_prompt_usage(unit, exercise, input_token, output_token, usage):
    """Log AI prompt token usage to prompt_usage.csv."""
    level = get_level_from_exercise(unit, exercise)
    user_ip = _get_client_ip()
    _append_csv_row(
        PROMPT_USAGE_FILENAME,
        ["Nr", "IP", "date", "unit", "exercise", "level", "input_token", "output_token", "usage"],
        lambda nr, now: [
            nr,
            user_ip,
            now,
            unit,
            exercise,
            level,
            input_token,
            output_token,
            clean_single_line(usage),
        ],
    )


def create_folder(folder):
    """Create a folder if it does not already exist."""
    if folder:
        os.makedirs(folder, exist_ok=True)


def create_file(file, first_line):
    """Create a new file with a header line if it does not already exist."""
    if not os.path.isfile(file) or os.path.getsize(file) == 0:
        with open(file, "w", encoding="utf-8") as filepath:
            filepath.write(first_line)


def _read_last_non_empty_line(path: str) -> str | None:
    """Read only the tail of a file to find its last non-empty line in O(1) memory."""
    if not os.path.isfile(path):
        return None
    file_size = os.path.getsize(path)
    if file_size == 0:
        return None

    with open(path, "rb") as fh:
        offset = file_size
        buffer = b""
        while offset > 0:
            read_size = min(_TAIL_CHUNK_BYTES, offset)
            offset -= read_size
            fh.seek(offset)
            buffer = fh.read(read_size) + buffer
            lines = [line for line in buffer.splitlines() if line.strip()]
            # Need at least 2 lines in buffer (or to have reached BOF) so the last line isn't truncated.
            if len(lines) >= 2 or offset == 0:
                return lines[-1].decode("utf-8", errors="replace") if lines else None
    return None


def get_next_number(file):
    """Determine the next sequential row number for a semicolon-delimited CSV file."""
    last_line = _read_last_non_empty_line(file)
    if not last_line:
        return 1
    first_field = last_line.split(";", 1)[0].strip().strip('"')
    try:
        return int(first_field) + 1
    except ValueError:
        return 1


def format_entry(input_text):
    if input_text is None:
        return ""
    output = str(input_text).replace("&nbsp;", " ")
    output = re.sub(r"<br\s*/?>", " ", output, flags=re.IGNORECASE)
    return clean_single_line(output)


def clean_single_line(text):
    if text is None:
        return ""
    return re.sub(r"\s+", " ", str(text)).strip()
