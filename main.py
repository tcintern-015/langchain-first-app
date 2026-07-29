"""
LangChain application - refactored to use LCEL (LangChain Expression Language).

Flow:
    user input -> LCEL chain (Prompt Template | Chat Model | Output Parser) -> AI response

Before (Day 1): we called prompt_template.invoke() and chat_model.invoke() as
two separate manual steps.
Now (LCEL): those steps - plus an output parser - are composed into a single
reusable chain with the "|" operator. See chains.py.

Run interactively:
    python main.py

Or run the built-in demo that asks the SAME question through all 3 personas:
    python main.py --demo
"""

import sys

from chains import run_chain
from personas import PERSONAS


def run_demo():
    """Asks the same question through every persona's LCEL chain so you can compare responses."""
    question = "How should I get better at solving coding problems?"
    print(f'Question: "{question}"\n')

    for persona in PERSONAS:
        print(f"===== {persona.upper()} =====")
        print(run_chain(persona, question))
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
    answer = run_chain(persona, question)
    print(answer)


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_interactive()
