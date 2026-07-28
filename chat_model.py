from langchain_openai import ChatOpenAI

import config


def get_chat_model(temperature: float = 0.7) -> ChatOpenAI:
    """
    Returns a configured LangChain Chat Model.
    Kept in its own function/file so main.py doesn't need to know
    which provider or model we're using under the hood.
    """
    return ChatOpenAI(
        model=config.CHAT_MODEL,
        temperature=temperature,
        api_key=config.OPENAI_API_KEY,
    )
