from __future__ import annotations
import json
from langchain_core.messages import HumanMessage
from .llm import get_llm
from prompts.templates import QUERY_RESOLUTION_PROMPT

def resolve_intent(question: str) -> dict:
    llm = get_llm()
    prompt = QUERY_RESOLUTION_PROMPT.format(question=question)

    msg = llm.invoke(prompt)
    text = msg.content.strip()

    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        parsed = {}

    # 🔒 STRICTLY control what enters graph state
    return {
        "question": question,
        "sql_intent": parsed.get("sql_intent", {
            "metrics": [],
            "dimensions": [],
            "filters": {},
            "time_grain": "unknown",
            "aggregation": "unknown",
            "limit": 10,
        })
    }

