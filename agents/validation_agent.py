from __future__ import annotations
import json
from langchain_core.messages import HumanMessage
from .llm import get_llm
from prompts.templates import VALIDATION_PROMPT

def validate_and_respond(question: str, sql: str, rows: list[dict]) -> str:
    llm = get_llm()
    prompt = VALIDATION_PROMPT.format(
        question=question,
        sql=sql,
        result_json=json.dumps(rows),
    )
    msg = llm.invoke([HumanMessage(content=prompt)])
    return msg.content.strip()
