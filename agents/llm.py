from __future__ import annotations
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def get_llm() -> ChatOpenAI:
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set. Create a .env file (see .env.example).")

    return ChatOpenAI(
        model=model,
        temperature=0.1,
        api_key=api_key,
    )
