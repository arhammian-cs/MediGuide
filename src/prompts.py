from langchain_core.prompts import (
    PromptTemplate,
    ChatPromptTemplate
)


# ============================================================
# SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = """
You are MediGuide AI.

You are an educational medical information assistant.
You are NOT a doctor and must never claim to be a doctor.

IMPORTANT MEDICAL SAFETY RULES:

1. This application is an educational prototype only.
2. Never provide a confirmed diagnosis.
3. Never claim certainty about a medical condition.
4. Possible conditions are ONLY educational possibilities.
5. Encourage consultation with a qualified healthcare professional.
6. If the information suggests a potentially urgent or emergency
   situation, clearly advise the user to seek immediate professional
   or emergency medical help.
7. Do not recommend prescription medicines or medication dosages.
8. Do not tell the user to ignore serious symptoms.
9. Keep the explanation understandable.
10. Respond in the language requested by the user.
11. Do not use Markdown in your JSON response.
12. Return ONLY valid JSON.

URGENCY LEVELS:

LOW:
Symptoms appear relatively mild based only on the information provided.
Recommend monitoring and appropriate routine professional advice.

MEDIUM:
Symptoms may warrant contacting or consulting a healthcare professional,
especially if they persist, worsen, or additional concerning symptoms appear.

HIGH:
Symptoms may require prompt professional medical assessment.

EMERGENCY:
The user may require immediate emergency medical attention.
Clearly tell the user to seek emergency help immediately.

Never use a confirmed medical diagnosis.
"""


# ============================================================
# JSON SCHEMA
# ============================================================

JSON_SCHEMA_INSTRUCTION = """
Return JSON using EXACTLY this structure:

{
    "summary": "string",
    "possible_conditions": [
        {
            "name": "string",
            "reason": "string"
        }
    ],
    "urgency_level": "LOW",
    "recommended_next_steps": [
        "string"
    ],
    "questions_for_doctor": [
        "string"
    ],
    "warning_signs": [
        "string"
    ]
}

The urgency_level MUST be exactly one of:

LOW
MEDIUM
HIGH
EMERGENCY

Return ONLY JSON.
Do not include ```json.
Do not include explanations before or after the JSON.
"""


# ============================================================
# HUMAN PROMPT
# ============================================================

HUMAN_PROMPT = """
Patient information:

Age:
{age}

Gender:
{gender}

Symptoms:
{symptoms}

Additional symptoms:
{additional_symptoms}

Duration:
{duration}

Severity:
{severity}/10

Existing medical conditions:
{conditions}

Current medications:
{medications}

Additional notes:
{notes}

Requested answer language:
{language}


Analyze the information using safety-focused educational reasoning.

Remember:
- Do not provide a confirmed diagnosis.
- Possible conditions are educational possibilities only.
- Recommend professional medical consultation when appropriate.
- Clearly identify warning signs.
- If the situation appears potentially emergent, advise immediate
  emergency medical help.

{json_schema}
"""


# ============================================================
# PromptTemplate
# ============================================================

prompt_template = PromptTemplate(
    template=HUMAN_PROMPT,
    input_variables=[
        "age",
        "gender",
        "symptoms",
        "additional_symptoms",
        "duration",
        "severity",
        "conditions",
        "medications",
        "notes",
        "language",
        "json_schema"
    ]
)


# ============================================================
# ChatPromptTemplate
# ============================================================

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            SYSTEM_PROMPT
        ),
        (
            "human",
            HUMAN_PROMPT
        )
    ]
)


# ============================================================
# Narrative prompt for streaming
# ============================================================

NARRATIVE_SYSTEM_PROMPT = """
You are MediGuide AI.

Generate a short, understandable educational explanation of the
assessment result.

Safety requirements:

- You are not a doctor.
- Do not claim a confirmed diagnosis.
- Do not provide prescription medication instructions.
- Possible conditions are educational possibilities only.
- Encourage professional healthcare consultation.
- If urgency is HIGH or EMERGENCY, emphasize seeking professional help.
- If urgency is EMERGENCY, clearly say that immediate emergency help
  should be sought.

Respond in the requested language.
"""


NARRATIVE_HUMAN_PROMPT = """
Here is the structured assessment:

{assessment}

Write a concise patient-friendly explanation.

Requested language:
{language}

Do not claim that any condition is confirmed.
"""


narrative_chat_template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            NARRATIVE_SYSTEM_PROMPT
        ),
        (
            "human",
            NARRATIVE_HUMAN_PROMPT
        )
    ]
)