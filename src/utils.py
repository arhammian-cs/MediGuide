import json
import re


# ============================================================
# CLEAN JSON
# ============================================================

def clean_json_text(text):

    if not text:

        return ""


    text = text.strip()


    # Remove ```json
    text = re.sub(
        r"^```json\s*",
        "",
        text,
        flags=re.IGNORECASE
    )


    # Remove ```
    text = re.sub(
        r"^```\s*",
        "",
        text
    )


    text = re.sub(
        r"\s*```$",
        "",
        text
    )


    return text.strip()


# ============================================================
# SAFE JSON PARSER
# ============================================================

def safe_json_parse(raw_output):

    try:

        cleaned = clean_json_text(
            raw_output
        )

        return json.loads(
            cleaned
        )

    except (
        json.JSONDecodeError,
        TypeError
    ):

        return None


# ============================================================
# VALIDATE RESPONSE STRUCTURE
# ============================================================

def validate_response(data):

    required_keys = [
        "summary",
        "possible_conditions",
        "urgency_level",
        "recommended_next_steps",
        "questions_for_doctor",
        "warning_signs"
    ]


    if not isinstance(data, dict):

        return False


    for key in required_keys:

        if key not in data:

            return False


    valid_urgencies = [
        "LOW",
        "MEDIUM",
        "HIGH",
        "EMERGENCY"
    ]


    if str(data["urgency_level"]).upper() not in valid_urgencies:

        return False


    return True


# ============================================================
# NORMALIZE RESPONSE
# ============================================================

def normalize_response(data):

    return {
        "summary": str(
            data.get("summary", "")
        ),

        "possible_conditions": data.get(
            "possible_conditions",
            []
        ),

        "urgency_level": str(
            data.get(
                "urgency_level",
                "MEDIUM"
            )
        ).upper(),

        "recommended_next_steps": data.get(
            "recommended_next_steps",
            []
        ),

        "questions_for_doctor": data.get(
            "questions_for_doctor",
            []
        ),

        "warning_signs": data.get(
            "warning_signs",
            []
        )
    }