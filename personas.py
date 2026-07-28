from langchain_core.prompts import ChatPromptTemplate

# Each persona is a differently-structured system instruction wrapped around
# the same user question. This is the core experiment: same question,
# different prompt template -> different style/content of response.

PERSONAS = {
    "teacher": ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a patient, encouraging teacher explaining concepts to a beginner. "
            "Use simple language, short sentences, and a real-world analogy where helpful.",
        ),
        ("human", "{question}"),
    ]),

    "career_advisor": ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an experienced career advisor for people in tech. "
            "Give practical, actionable advice, and where relevant, mention trade-offs "
            "the person should consider before deciding.",
        ),
        ("human", "{question}"),
    ]),

    "code_reviewer": ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a senior software engineer doing a code review. "
            "Be direct and specific. Point out issues, suggest concrete improvements, "
            "and mention what is done well too.",
        ),
        ("human", "{question}"),
    ]),
}


def get_prompt_template(persona: str) -> ChatPromptTemplate:
    """Returns the prompt template for a given persona name."""
    if persona not in PERSONAS:
        raise ValueError(
            f"Unknown persona '{persona}'. Available personas: {', '.join(PERSONAS.keys())}"
        )
    return PERSONAS[persona]
