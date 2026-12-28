import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=temperature,
            max_tokens=1000
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2",
            temperature=temperature
        )

    else:
        raise ValueError(
            "Invalid LLM_PROVIDER. Choose 'groq' or 'ollama'."
        )


def get_summary_llm():

    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        max_tokens=2000
    )