import os
import re
from datetime import datetime
from pathlib import Path

from flask import request, session

from data.data_processing.exercises import (
    get_category_from_exercise,
    get_level_from_exercise,
    get_subcategory_from_exercise,
)
from users.users.settings import get_theme, is_feedback_enabled
from webapp.i18n import get_language

LOGS_DIR = str(Path(__file__).resolve().parents[2] / "logs")
EXERCISE_COMPLETED_PATH = os.path.join(LOGS_DIR, "exercise_completed.csv")
NEW_SIGNUP_PATH = os.path.join(LOGS_DIR, "new_signups.csv")
QUESTION_FLAGGED_PATH = os.path.join(LOGS_DIR, "question_flagged.csv")
PROGRESS_DELETED_PATH = os.path.join(LOGS_DIR, "progress_deleted_from_session.csv")
PROMPT_USAGE_PATH = os.path.join(LOGS_DIR, "prompt_usage.csv")


def _get_client_ip():
    forwarded_for = request.headers.get("X-Forwarded-For", request.remote_addr)
    return forwarded_for.split(",")[0].strip()


def _append_csv_line(path, header, row_builder):
    create_folder(LOGS_DIR)
    create_file(path, header)
    next_nr = get_next_number(path)
    line = row_builder(next_nr, datetime.now())
    with open(path, "a", encoding="utf-8") as filepath:
        filepath.write(f"\n{line}")


def log_exercise_completed(unit, exercise, score, email=None):
    """Log the completion of an exercise with metadata to exercise_completed.csv."""
    level = get_level_from_exercise(unit, exercise)
    category = get_category_from_exercise(unit, exercise)
    subcategory = get_subcategory_from_exercise(unit, exercise)
    user_ip = _get_client_ip()
    language = get_language(request, session)
    feedback = is_feedback_enabled()
    theme = get_theme()

    _append_csv_line(
        EXERCISE_COMPLETED_PATH,
        "Nr; email; IP; date; unit; exercise; level; category; subcategory; score; language; feedback-enabled; theme",
        lambda nr, now: (
            f"{nr}; {email}; {user_ip}; {now}; {unit}; {exercise}; "
            f"{level}; {category}; {subcategory}; {score}; {language}; {feedback}; {theme}"
        ),
    )


def log_new_signup(user):
    """Log a new user signup to new_signups.csv."""
    _append_csv_line(
        NEW_SIGNUP_PATH,
        "Nr; date; ID; email",
        lambda nr, now: f"{nr}; {now}, {user.id}; {user.email}",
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
    language = get_language(request, session)

    result = format_entry(result)
    feedback_message = format_entry(feedback_message)
    user_answer = format_entry(user_answer)
    reason = format_entry(reason)

    _append_csv_line(
        QUESTION_FLAGGED_PATH,
        "Nr; email; IP; date; unit; exercise; question_id; language; result; feedback_message; user_answer; reason;",
        lambda nr, now: (
            f"{nr}; {email}; {user_ip}; {now}; {unit}; {exercise}; {question_id}; "
            f"{language}; {result}; {feedback_message}; {user_answer}; {reason}"
        ),
    )


def log_progress_deleted_from_session(unit, exercise):
    """Log deleted session progress to progress_deleted_from_session.csv."""
    user_ip = _get_client_ip()
    _append_csv_line(
        PROGRESS_DELETED_PATH,
        "Nr; IP; date; unit; exercise",
        lambda nr, now: f"{nr}; {user_ip}; {now}; {unit}; {exercise}",
    )


def log_prompt_usage(unit, exercise, input_token, output_token, usage):
    """Log AI prompt token usage to prompt_usage.csv."""
    level = get_level_from_exercise(unit, exercise)
    user_ip = _get_client_ip()
    _append_csv_line(
        PROMPT_USAGE_PATH,
        "Nr; IP; date; unit; exercise; level; input_token; output_token; usage",
        lambda nr, now: f"{nr}; {user_ip}; {now}; {unit}; {exercise}; {level}; {input_token}; {output_token}; {usage}",
    )


def create_folder(folder):
    """Create a folder if it does not already exist."""
    os.makedirs(folder, exist_ok=True)


def create_file(file, first_line):
    """Create a new file with a header line if it does not already exist."""
    if not os.path.isfile(file):
        with open(file, "w", encoding="utf-8") as filepath:
            filepath.write(first_line)


def get_next_number(file):
    """Determine the next sequential row number for a semicolon-delimited CSV file."""
    next_nr = 1
    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as filepath:
            lines = [line for line in filepath if line.strip()]
            if len(lines) > 1:
                last_line = lines[-1]
                try:
                    last_nr = int(last_line.split(";")[0])
                    next_nr = last_nr + 1
                except ValueError:
                    pass

    return next_nr


def format_entry(input_text):
    output = input_text.replace("&nbsp;", "")
    output = output.replace("<br>", "")
    return clean_single_line(output)


def clean_single_line(text):
    if text is None:
        return ""
    return re.sub(r"\s+", " ", str(text)).strip()
