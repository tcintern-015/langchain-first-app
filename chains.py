"""
LCEL (LangChain Expression Language) chains.

LCEL lets you connect Runnables - Prompt Templates, Chat Models, Output
Parsers, etc - using the "|" (pipe) operator. Each piece is a "Runnable":
something with a standard .invoke() (and .stream() / .batch()) interface,
so they all snap together the same way regardless of what they do.

    prompt_template | chat_model | output_parser

The output of each step becomes the input of the next step automatically.
"""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable

from chat_model import get_chat_model
from personas import PERSONAS, get_prompt_template

chat_model = get_chat_model()
output_parser = StrOutputParser()  # converts the model's raw message into a plain string

# Build one LCEL chain per persona, once, and reuse them.
# Each chain is: Prompt Template -> Chat Model -> Output Parser
_chains: dict[str, Runnable] = {
    persona: get_prompt_template(persona) | chat_model | output_parser
    for persona in PERSONAS
}


def get_chain(persona: str) -> Runnable:
    """Returns the pre-built LCEL chain for a given persona."""
    if persona not in _chains:
        raise ValueError(
            f"Unknown persona '{persona}'. Available personas: {', '.join(_chains.keys())}"
        )
    return _chains[persona]


def run_chain(persona: str, question: str) -> str:
    """Convenience wrapper: builds the input dict and invokes the chain in one call."""
    chain = get_chain(persona)
    return chain.invoke({"question": question})
