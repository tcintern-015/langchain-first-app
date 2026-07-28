"""
Bonus: Direct API call vs LangChain - side by side.

This shows the SAME task (ask a "teacher persona" to explain something)
done two ways, so the difference in code is easy to see.
"""

from openai import OpenAI
from langchain_core.prompts import ChatPromptTemplate

import config
from chat_model import get_chat_model

question = "What is recursion?"


# ---------- Approach 1: Direct API call (no LangChain) ----------

def direct_api_call() -> str:
    client = OpenAI(api_key=config.OPENAI_API_KEY)

    response = client.chat.completions.create(
        model=config.CHAT_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a patient, encouraging teacher explaining concepts to a beginner.",
            },
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content


# ---------- Approach 2: LangChain ----------

def langchain_call() -> str:
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are a patient, encouraging teacher explaining concepts to a beginner."),
        ("human", "{question}"),
    ])
    chat_model = get_chat_model()

    prompt = prompt_template.invoke({"question": question})
    response = chat_model.invoke(prompt)
    return response.content


if __name__ == "__main__":
    print("=== Direct API call ===")
    print(direct_api_call())

    print("\n=== LangChain call ===")
    print(langchain_call())

    print(
        "\nNotice: the LangChain version separates the prompt (template) from the "
        "call itself. That doesn't matter much for one call, but it means the "
        "'teacher' template can be reused anywhere in the app - and swapped out "
        "for a different persona - without touching the API-calling code."
    )
