import json
import os

from flask import current_app
from huggingface_hub import InferenceClient
from huggingface_hub.errors import BadRequestError, HfHubHTTPError

from data.data_processing.exercises import get_level_from_exercise

response_format = {
    "type": "json_schema",
    "json_schema": {
        "name": "exercise_feedback",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "inquiry_correct": {
                    "type": "string",
                    "enum": ["yes", "no"]
                },
                "meaning_coherent": {
                    "type": "string",
                    "enum": ["yes", "no"]
                },
                "translation": {
                    "type": "string"
                },
                "cefr_level": {
                    "type": "string",
                },
                "commentary": {
                    "type": "string"
                }
            },
            "required": [
                "inquiry_correct",
                "meaning_coherent",
                "translation",
                "cefr_level",
                "commentary",
            ],
            "additionalProperties": False
        }
    }
}

model = {
    'A1': 'openai/gpt-oss-120b:groq',
    'A2': 'openai/gpt-oss-120b:groq',
    'B1': 'openai/gpt-oss-120b:groq',
    'B2': 'openai/gpt-oss-120b:groq',
    'C1': 'openai/gpt-oss-120b:groq',
    'C2': 'openai/gpt-oss-120b:groq',
}


TRANSIENT_HTTP_STATUSES = {429, 500, 502, 503, 504}


def get_response_from_prompt(unit, exercise, prompt, on_usage=None):
    """Call the HF Router/Groq chat model with strict JSON schema (`response_format`) and return the parsed dict, or None on recoverable failures.

    Retries once at temperature 0.2 on `json_validate_failed`. Returns None when `HF_TOKEN` is missing,
    retry still fails JSON validation, or transient HTTP/network errors (429/5xx, timeout, connection) occur;
    re-raises unexpected API errors. Invokes `on_usage(unit, exercise, input_tokens, output_tokens, usage)` per call.
    """
    api_key = os.environ.get("HF_TOKEN")
    if not api_key:
        current_app.logger.error("HF_TOKEN environment variable is not set")
        return None

    client = InferenceClient(
        api_key=api_key,
        base_url="https://router.huggingface.co/v1",
    )

    level = get_level_from_exercise(unit, exercise)

    def make_request(temperature):
        response = client.chat.completions.create(
            model=model[level],
            messages=[
                {
                    "role": "user",
                    "content": prompt + "\nReturn your response in JSON format.",
                }
            ],
            temperature=temperature,
            max_tokens=1000,
            response_format=response_format,
            extra_body={
                "reasoning_effort": "low"
            }
        )

        input_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens
        usage = response.usage

        if on_usage is not None:
            on_usage(unit, exercise, input_tokens, output_tokens, usage)

        return json.loads(response.choices[0].message.content)

    try:
        try:
            return make_request(temperature=0.7)

        except BadRequestError as e:
            if "json_validate_failed" not in str(e):
                raise

            # Retry once
            return make_request(temperature=0.2)

    except BadRequestError as e:
        if "json_validate_failed" not in str(e):
            raise
        return None

    except HfHubHTTPError as e:
        if e.response is not None and e.response.status_code in TRANSIENT_HTTP_STATUSES:
            current_app.logger.warning("Hugging Face/Groq unavailable: %s", e)
            return None
        raise

    except (TimeoutError, ConnectionError) as e:
        current_app.logger.warning("Hugging Face/Groq connection error: %s", e)
        return None
