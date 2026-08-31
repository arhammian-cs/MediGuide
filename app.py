import json
import streamlit as st


from src.config import (
    GENDER_OPTIONS,
    DURATION_OPTIONS,
    LANGUAGE_OPTIONS,
    SYMPTOM_OPTIONS,
    CACHE_OPTIONS,
    MODEL_NAME,
    validate_api_key
)


from src.prompts import (
    JSON_SCHEMA_INSTRUCTION
)


from src.chains import (
    create_llm,
    create_assessment_chain,
    stream_narrative
)


from src.cache_manager import (
    set_cache
)


from src.utils import (
    safe_json_parse,
    validate_response,
    normalize_response
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="MediGuide AI",
    page_icon="🩺",
    layout="wide"
)
st.set_page_config(
    page_title="MediGuide AI",
    page_icon="🩺",
    layout="wide"
)


# ============================================================
# API KEY GATE
# ============================================================

if "api_key" not in st.session_state:
    st.session_state.api_key = ""


if not st.session_state.api_key:

    st.title("🩺 MediGuide AI")

    st.subheader("🔐 OpenAI API Key Required")

    st.info(
        "Please enter your OpenAI API key to continue "
        "to the MediGuide AI application."
    )

    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-..."
    )

    st.caption(
        "Your API key is used to connect MediGuide AI "
        "to the OpenAI model."
    )

    if st.button(
        "Continue →",
        type="primary",
        use_container_width=True
    ):

        if not api_key.strip():

            st.error(
                "Please enter your OpenAI API key."
            )

        elif not api_key.startswith("sk-"):

            st.error(
                "Please enter a valid OpenAI API key."
            )

        else:

            st.session_state.api_key = api_key.strip()

            st.rerun()

    st.stop()


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
    }

    .subtitle {
        font-size: 18px;
        color: #666;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("🩺 MediGuide AI")

st.sidebar.write(
    "AI-Powered Medical Symptom Assessment "
    "and Patient Guidance Assistant"
)


st.sidebar.warning(
    """
    ⚠️ Medical Disclaimer

    This application is an educational AI prototype.

    It is NOT a doctor, diagnosis system,
    emergency service, or replacement for
    professional medical treatment.

    Always consult a qualified healthcare professional.
    """
)


st.sidebar.divider()


st.sidebar.subheader(
    "⚙️ Model Configuration"
)


st.sidebar.write(
    f"Model: `{MODEL_NAME}`"
)


language = st.sidebar.selectbox(
    "Default response language",
    LANGUAGE_OPTIONS
)


cache_type = st.sidebar.selectbox(
    "Cache mode",
    CACHE_OPTIONS
)


if st.sidebar.button(
    "Apply Cache"
):

    message = set_cache(
        cache_type
    )

    st.sidebar.success(
        message
    )


# ============================================================
# MAIN HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🩺 MediGuide AI</div>',
    unsafe_allow_html=True
)


st.markdown(
    '<div class="subtitle">'
    'AI-Powered Medical Symptom Assessment and Patient Guidance Assistant'
    '</div>',
    unsafe_allow_html=True
)


st.write("")


# ============================================================
# MAIN SAFETY WARNING
# ============================================================

st.error(
    """
    🚨 IMPORTANT MEDICAL SAFETY NOTICE

    MediGuide AI is an educational AI prototype only.

    It is NOT a replacement for a licensed doctor,
    professional diagnosis, emergency service,
    or medical treatment.

    This system never provides confirmed diagnoses.

    If you believe you are experiencing a medical emergency,
    seek immediate professional emergency help.
    """
)


# ============================================================
# PATIENT INFORMATION
# ============================================================

st.header("👤 Patient Information")


col1, col2 = st.columns(2)


with col1:

    age = st.text_input(
        "Age",
        placeholder="Enter age"
    )


with col2:

    gender = st.selectbox(
        "Gender",
        GENDER_OPTIONS
    )


# ============================================================
# SYMPTOMS
# ============================================================

st.subheader("🩺 Symptoms")


symptoms = st.multiselect(
    "Select symptoms",
    SYMPTOM_OPTIONS
)


additional_symptoms = st.text_area(
    "Other symptoms",
    placeholder="Describe any additional symptoms..."
)


# ============================================================
# DURATION + SEVERITY
# ============================================================

col1, col2 = st.columns(2)


with col1:

    duration = st.selectbox(
        "Duration of symptoms",
        DURATION_OPTIONS
    )


with col2:

    severity = st.slider(
        "Severity",
        min_value=1,
        max_value=10,
        value=5,
        help="1 = very mild, 10 = very severe"
    )


# ============================================================
# MEDICAL CONTEXT
# ============================================================

st.subheader(
    "📋 Additional Medical Context"
)


conditions = st.text_area(
    "Existing medical conditions",
    placeholder="Example: asthma, diabetes, none..."
)


medications = st.text_area(
    "Current medications",
    placeholder="List current medications if applicable..."
)


notes = st.text_area(
    "Additional notes",
    placeholder="Anything else the patient wants to mention..."
)


# ============================================================
# LANGUAGE
# ============================================================

language = st.selectbox(
    "Answer language",
    LANGUAGE_OPTIONS,
    index=LANGUAGE_OPTIONS.index(
        language
    )
)


# ============================================================
# SUBMIT
# ============================================================

submit = st.button(
    "🔍 Assess Symptoms",
    type="primary",
    use_container_width=True
)


# ============================================================
# PROCESS REQUEST
# ============================================================

if submit:

    # --------------------------------------------------------
    # Validate symptoms
    # --------------------------------------------------------

    if not symptoms and not additional_symptoms.strip():

        st.error(
            "Please enter at least one symptom."
        )

        st.stop()


    # --------------------------------------------------------
    # Validate age
    # --------------------------------------------------------

    if not age.strip():

        st.error(
            "Please enter the patient's age."
        )

        st.stop()


    # --------------------------------------------------------
    # Validate API key
    # --------------------------------------------------------

    try:

        validate_api_key()

    except ValueError as error:

        st.error(
            str(error)
        )

        st.stop()


    # --------------------------------------------------------
    # Prepare input data
    # --------------------------------------------------------

    symptom_text = ", ".join(
        symptoms
    )


    inputs = {

        "age": age,

        "gender": gender,

        "symptoms": symptom_text,

        "additional_symptoms": (
            additional_symptoms
        ),

        "duration": duration,

        "severity": severity,

        "conditions": conditions,

        "medications": medications,

        "notes": notes,

        "language": language,

        "json_schema": (
            JSON_SCHEMA_INSTRUCTION
        )
    }


    # --------------------------------------------------------
    # Enable selected cache
    # --------------------------------------------------------

    set_cache(
        cache_type
    )


    # --------------------------------------------------------
    # Create chain
    # --------------------------------------------------------

    try:

        chain = create_assessment_chain(
    st.session_state.api_key
    )

    except Exception as error:

        st.error(
            f"Could not initialize the AI model: {error}"
        )

        st.stop()


    # --------------------------------------------------------
    # Call LLM
    # --------------------------------------------------------

    with st.spinner(
        "Analyzing information..."
    ):

        try:

            result = chain.invoke(
                inputs
            )

        except Exception as error:

            st.error(
                "The AI request failed."
            )

            st.exception(
                error
            )

            st.stop()


    # --------------------------------------------------------
    # Extract response
    # --------------------------------------------------------

    if isinstance(result, dict):

        raw_output = result.get(
            "text",
            ""
        )

    else:

        raw_output = str(
            result
        )


    # --------------------------------------------------------
    # Parse JSON
    # --------------------------------------------------------

    data = safe_json_parse(
        raw_output
    )


    # --------------------------------------------------------
    # Handle invalid JSON
    # --------------------------------------------------------

    if data is None:

        st.error(
            "The AI returned an unexpected response."
        )

        with st.expander(
            "Debug: Raw AI Response"
        ):

            st.code(
                raw_output
            )

        st.stop()


    # --------------------------------------------------------
    # Validate structure
    # --------------------------------------------------------

    if not validate_response(
        data
    ):

        st.error(
            "The AI response did not match the required structure."
        )

        with st.expander(
            "Debug: Parsed Response"
        ):

            st.json(
                data
            )

        st.stop()


    data = normalize_response(
        data
    )


    # ========================================================
    # RESULTS
    # ========================================================

    st.divider()

    st.header(
        "📊 Assessment Results"
    )


    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    st.subheader(
        "📋 Symptom Summary"
    )

    st.info(
        data["summary"]
    )


    # --------------------------------------------------------
    # Urgency
    # --------------------------------------------------------

    urgency = data[
        "urgency_level"
    ].upper()


    st.subheader(
        "🚦 Urgency Level"
    )


    if urgency == "LOW":

        st.success(
            "LOW"
        )


    elif urgency == "MEDIUM":

        st.warning(
            "MEDIUM"
        )


    elif urgency == "HIGH":

        st.error(
            "HIGH"
        )


    elif urgency == "EMERGENCY":

        st.error(
            "🚨 EMERGENCY — Seek emergency medical help immediately."
        )


    # --------------------------------------------------------
    # Tabs
    # --------------------------------------------------------

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "🔎 Possible Conditions",
            "➡️ Next Steps",
            "👨‍⚕️ Doctor Questions",
            "⚠️ Warning Signs"
        ]
    )


    # --------------------------------------------------------
    # Possible Conditions
    # --------------------------------------------------------

    with tab1:

        st.caption(
            "For educational information only. "
            "These are not confirmed diagnoses."
        )


        for condition in data[
            "possible_conditions"
        ]:

            with st.expander(
                condition.get(
                    "name",
                    "Possible condition"
                )
            ):

                st.write(
                    condition.get(
                        "reason",
                        ""
                    )
                )


    # --------------------------------------------------------
    # Next Steps
    # --------------------------------------------------------

    with tab2:

        for step in data[
            "recommended_next_steps"
        ]:

            st.write(
                f"• {step}"
            )


    # --------------------------------------------------------
    # Doctor Questions
    # --------------------------------------------------------

    with tab3:

        for question in data[
            "questions_for_doctor"
        ]:

            st.write(
                f"• {question}"
            )


    # --------------------------------------------------------
    # Warning Signs
    # --------------------------------------------------------

    with tab4:

        for warning in data[
            "warning_signs"
        ]:

            st.error(
                warning
            )


    # ========================================================
    # STREAMING NARRATIVE
    # ========================================================

    st.divider()

    st.subheader(
        "💬 AI Guidance"
    )


    st.caption(
        "Educational guidance generated from the submitted information."
    )


    try:

        llm = create_llm()


        assessment_text = json.dumps(
            data,
            ensure_ascii=False,
            indent=2
        )


        st.write_stream(
            stream_narrative(
                llm,
                assessment_text,
                language
            )
        )


    except Exception as error:

        st.warning(
            "The streaming explanation could not be generated."
        )

        st.exception(
            error
        )


    # ========================================================
    # FINAL DISCLAIMER
    # ========================================================

    st.divider()

    st.warning(
        """
        ⚠️ Final Medical Disclaimer

        This result is educational information generated by an AI system.
        It is not a medical diagnosis and should not replace advice from
        a qualified healthcare professional.

        If symptoms are severe, worsening, or potentially life-threatening,
        seek appropriate professional or emergency medical care immediately.
        """
    )