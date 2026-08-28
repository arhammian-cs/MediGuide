from langchain_openai import ChatOpenAI

from src.config import (
    MODEL_NAME,
    TEMPERATURE
)

from src.prompts import (
    chat_prompt_template,
    narrative_chat_template
)


# ============================================================
# CREATE LLM
# ============================================================

def create_llm():

    llm = ChatOpenAI(
        model=MODEL_NAME,
        temperature=TEMPERATURE
    )

    return llm


# ============================================================
# CREATE ASSESSMENT CHAIN
# ============================================================

def create_assessment_chain():

    llm = create_llm()

    # Modern LangChain syntax
    chain = chat_prompt_template | llm

    return chain


# ============================================================
# RAW MESSAGE DEMO
# ============================================================

def create_message_demo():

    from langchain_core.messages import (
        SystemMessage,
        HumanMessage,
        AIMessage
    )

    messages = [
        SystemMessage(
            content="You are MediGuide AI, an educational assistant."
        ),

        HumanMessage(
            content="The user has a headache."
        ),

        AIMessage(
            content="I can provide general educational information."
        )
    ]

    return messages


# ============================================================
# STREAM NARRATIVE
# ============================================================

def stream_narrative(
    llm,
    assessment,
    language
):

    messages = narrative_chat_template.format_messages(
        assessment=assessment,
        language=language
    )

    for chunk in llm.stream(messages):

        if chunk.content:

            yield chunk.content