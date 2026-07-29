# My First LangChain Application (now using LCEL)

A simple AI assistant that takes a user's question, runs it through a **Prompt Template** (one of 3 personas), sends it to a **Chat Model**, and returns the AI's response — composed as a single **LCEL** (LangChain Expression Language) chain.

> **Day 2 update:** originally this called `prompt_template.invoke()` and `chat_model.invoke()` as two separate manual steps. It's now refactored to use LCEL: `prompt_template | chat_model | output_parser`, built once per persona in `chains.py`.

## What is LCEL?

LCEL is LangChain's way of connecting components ("**Runnables**") with the `|` (pipe) operator, similar to piping commands in a terminal — the output of one step becomes the input of the next.

```python
chain = prompt_template | chat_model | output_parser
result = chain.invoke({"question": "..."})
```

Every piece in that pipe (a Prompt Template, a Chat Model, an Output Parser) implements the same `Runnable` interface (`.invoke()`, `.stream()`, `.batch()`), which is why they can all snap together the same way regardless of what each one does internally.

## Basic Prompt → Model → Output Flow

```
User input
   │
   ▼
Prompt Template   (wraps the question in a persona - Teacher / Career Advisor / Code Reviewer)
   │
   ▼
Chat Model         (sends the formatted prompt to the LLM)
   │
   ▼
Output Parser       (turns the model's raw message into a plain string)
   │
   ▼
AI Response
```
All three middle steps are composed into **one LCEL chain** instead of being called manually one by one.

## Project Structure

```
langchain-first-app/
├── main.py                          # Entry point - accepts user input, ties everything together
├── chains.py                         # LCEL chains: Prompt Template | Chat Model | Output Parser, per persona
├── personas.py                       # Prompt Templates for 3 personas
├── chat_model.py                     # Chat Model setup, isolated from the rest of the app
├── config.py                         # Loads environment variables (.env)
├── compare_direct_vs_langchain.py    # Bonus: same task, direct API call vs LCEL chain, side by side
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your OpenAI API key:
   ```bash
   cp .env.example .env
   ```

## Run it

**Interactive mode** — choose a persona, ask your own question:
```bash
python main.py
```

**Demo mode** — asks the SAME question through all 3 personas back-to-back, so you can compare the responses:
```bash
python main.py --demo
```

**Compare direct API vs LangChain:**
```bash
python compare_direct_vs_langchain.py
```

## The 3 Personas

| Persona | What it does differently |
|---|---|
| `teacher` | Simple language, beginner-friendly, uses analogies |
| `career_advisor` | Practical advice, mentions trade-offs |
| `code_reviewer` | Direct, specific, points out issues and improvements |

Same question, same underlying model — the **only** thing that changes is the Prompt Template, which is exactly the point of this exercise: prompt templates let you reshape how the model responds without touching the rest of your code.

## Notes

- `.env` is git-ignored — never commit real API keys.
- This app keeps things intentionally simple (no conversation memory, no streaming) to focus on the core workflow: input → prompt template → model → response.
- `chains.py` builds each persona's chain once at import time and reuses it, rather than rebuilding the chain on every request.
