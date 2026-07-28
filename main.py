"""
Your First LangChain Application.

Flow:
    user input -> Prompt Template (persona) -> Chat Model -> AI response

Run interactively:
    python main.py

Or run the built-in demo that asks the SAME question through all 3 personas:
    python main.py --demo
"""

import sys

from chat_model import get_chat_model
from personas import get_prompt_template, PERSONAS

chat_model = get_chat_model()


def ask(persona: str, question: str) -> str:
    """Runs one question through the chosen persona's prompt template and the chat model."""
    prompt_template = get_prompt_template(persona)

    # Basic LangChain workflow: format the prompt, then invoke the model with it
    prompt = prompt_template.invoke({"question": question})
    response = chat_model.invoke(prompt)

    return response.content


def run_demo():
    """Asks the same question through every persona so you can compare responses."""
    question = "How should I get better at solving coding problems?"
    print(f'Question: "{question}"\n')

    for persona in PERSONAS:
        print(f"===== {persona.upper()} =====")
        print(ask(persona, question))
        print()


def run_interactive():
    print("Available personas:", ", ".join(PERSONAS.keys()))
    persona = input("Choose a persona: ").strip().lower()

    if persona not in PERSONAS:
        print(f"Unknown persona '{persona}'. Choose one of: {', '.join(PERSONAS.keys())}")
        return

    question = input("Ask your question: ").strip()
    if not question:
        print("No question entered, exiting.")
        return

    print("\nThinking...\n")
    answer = ask(persona, question)
    print(answer)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_interactive()
