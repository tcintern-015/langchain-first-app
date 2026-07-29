"""
Bonus: Direct API call vs LangChain - side by side.

This shows the SAME task (ask a "teacher persona" to explain something)
done two ways, so the difference in code is easy to see.
"""

from openai import OpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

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


# ---------- Approach 2: LangChain, composed with LCEL ----------

def langchain_call() -> str:
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "You are a patient, encouraging teacher explaining concepts to a beginner."),
        ("human", "{question}"),
    ])
    chat_model = get_chat_model()
    output_parser = StrOutputParser()

    # LCEL: pipe the three Runnables together into one chain
    chain = prompt_template | chat_model | output_parser
    return chain.invoke({"question": question})


if __name__ == "__main__":
    print("=== Direct API call ===")
    print(direct_api_call())

    print("\n=== LangChain call ===")
    print(langchain_call())

    print(
        "\nNotice: the LangChain version composes prompt -> model -> parser into a "
        "single LCEL chain with '|'. That doesn't matter much for one call, but it "
        "means the same three-piece pipeline (with a different prompt template) can "
        "be reused anywhere in the app without rewriting any calling code - see "
        "chains.py, where every persona reuses this exact pattern."
    )
