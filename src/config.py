import os
from dotenv import load_dotenv


# Load environment variables from .env
load_dotenv()


# -----------------------------
# API / MODEL CONFIGURATION
# -----------------------------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MODEL_NAME = "gpt-4o-mini"

TEMPERATURE = 0


# -----------------------------
# FORM OPTIONS
# -----------------------------

GENDER_OPTIONS = [
    "Male",
    "Female",
    "Other",
    "Prefer not to say"
]


DURATION_OPTIONS = [
    "Less than 1 day",
    "1-3 days",
    "4-7 days",
    "1-2 weeks",
    "More than 2 weeks"
]


LANGUAGE_OPTIONS = [
    "English",
    "Urdu"
]


SYMPTOM_OPTIONS = [
    "Fever",
    "Cough",
    "Headache",
    "Sore throat",
    "Runny nose",
    "Nausea",
    "Vomiting",
    "Abdominal pain",
    "Chest pain",
    "Shortness of breath",
    "Fatigue",
    "Dizziness"
]


CACHE_OPTIONS = [
    "No Cache",
    "InMemoryCache",
    "SQLiteCache"
]


# -----------------------------
# VALIDATION
# -----------------------------

def validate_api_key():

    if not OPENAI_API_KEY:

        raise ValueError(
            "OPENAI_API_KEY is missing. "
            "Please add it to your .env file."
        )

