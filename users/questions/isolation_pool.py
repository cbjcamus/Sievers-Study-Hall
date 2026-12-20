import random

from data.data_processing.exercises import (
    Subcategory,
    get_sibling_exercises_by_subcategory,
    get_subcategory_from_exercise,
)
from data.data_processing.total_questions import total_question_exercises
from users.progress.progress import (
    compute_answered_questions_exercise,
    is_exercise_completed,
)
from users.questions.pick_a_question import pick_a_question
from users.users.settings import (
    is_mix_isolation_exercises_enabled,
    is_mix_short_writing_exercises_enabled,
)

_POOLABLE_SUBCATEGORY_CONFIG = {
    Subcategory.isolation: (is_mix_isolation_exercises_enabled, "exercise.title_isolation_mixed"),
    Subcategory.short_writing: (
        is_mix_short_writing_exercises_enabled,
        "exercise.title_short_writing_mixed",
    ),
}


def get_active_exercise_pool(unit, exercise) -> list[int] | None:
    """
    Return the list of sibling exercise IDs for (unit, exercise) when the matching
    mixed-exercise setting is enabled for its subcategory and the unit+level has
    more than one exercise in that subcategory. Otherwise return None.
    """
    subcategory = get_subcategory_from_exercise(unit, exercise)
    config = _POOLABLE_SUBCATEGORY_CONFIG.get(subcategory)
    if config is None:
        return None

    is_enabled, _ = config
    if not is_enabled():
        return None

    siblings = get_sibling_exercises_by_subcategory(unit, exercise, subcategory)
    if len(siblings) <= 1:
        return None

    return siblings


# Backwards-compatible alias
get_active_isolation_pool = get_active_exercise_pool


def get_mixed_title_key(unit, exercise) -> str:
    """Return the i18n key for the mixed-pool heading matching (unit, exercise)."""
    subcategory = get_subcategory_from_exercise(unit, exercise)
    config = _POOLABLE_SUBCATEGORY_CONFIG.get(subcategory)
    if config is not None:
        return config[1]
    return "exercise.title_isolation_mixed"


def compute_pool_question_counts(session, unit, pool: list[int]) -> tuple[int, int]:
    """Return (answered_questions, total_questions) summed across all exercises in pool."""
    total_answered = 0
    total_questions = 0
    unit_totals = total_question_exercises.get(unit, {})

    for ex in pool:
        ex_total = int(unit_totals.get(ex, 0) or 0)
        ex_answered = int(compute_answered_questions_exercise(session, unit, ex) or 0)
        total_questions += ex_total
        total_answered += min(ex_answered, ex_total)

    return total_answered, total_questions


def is_isolation_pool_finished(session, unit, pool: list[int]) -> bool:
    """Return True only when every exercise in the pool has no unanswered questions."""
    unit_totals = total_question_exercises.get(unit, {})

    for ex in pool:
        if is_exercise_completed(unit, ex, session):
            continue

        ex_total = int(unit_totals.get(ex, 0) or 0)
        ex_answered = int(compute_answered_questions_exercise(session, unit, ex) or 0)
        if ex_answered < ex_total:
            return False

        # Defensive check in case stored progress contains stale Nr values.
        if pick_a_question(session, unit, ex) is not None:
            return False

    return True


def pick_pooled_isolation_question(session, unit, pool: list[int]) -> tuple[int, int] | None:
    """
    Pick an unanswered (exercise, question_id) uniformly across all exercises in pool.

    Weights each unfinished sibling exercise by its remaining unanswered question count,
    so every remaining question across the pool has equal probability.
    """
    unit_totals = total_question_exercises.get(unit, {})
    candidates: list[tuple[int, int]] = []

    for ex in pool:
        if is_exercise_completed(unit, ex, session):
            continue
        ex_total = int(unit_totals.get(ex, 0) or 0)
        ex_answered = int(compute_answered_questions_exercise(session, unit, ex) or 0)
        remaining = ex_total - ex_answered
        if remaining > 0:
            candidates.append((ex, remaining))

    checked: set[int] = set()
    while candidates:
        exercises = [ex for ex, _ in candidates]
        weights = [w for _, w in candidates]
        chosen_ex = random.choices(exercises, weights=weights, k=1)[0]
        checked.add(chosen_ex)

        question_id = pick_a_question(session, unit, chosen_ex)
        if question_id is not None:
            return chosen_ex, question_id

        candidates = [(ex, w) for ex, w in candidates if ex != chosen_ex]

    # Fallback for any exercise whose count reached total due to stale Nr values.
    for ex in pool:
        if ex in checked or is_exercise_completed(unit, ex, session):
            continue
        question_id = pick_a_question(session, unit, ex)
        if question_id is not None:
            return ex, question_id

    return None
