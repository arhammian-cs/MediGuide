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

from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain

from src.config import (
    MODEL_NAME,
    TEMPERATURE
)

from src.prompts import (
    chat_prompt_template,
    narrative_chat_template
)


def create_llm(api_key):

    return ChatOpenAI(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        api_key=api_key
    )


def create_assessment_chain(api_key):

    llm = create_llm(api_key)

    return LLMChain(
        llm=llm,
        prompt=chat_prompt_template
    )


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