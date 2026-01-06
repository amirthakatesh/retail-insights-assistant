from __future__ import annotations
import json
import duckdb
from langchain_core.messages import HumanMessage
from .llm import get_llm
from prompts.templates import SQL_GENERATION_PROMPT
from agents.sql_utils import clean_sql

def generate_sql(columns: list[str], intent: dict) -> str:
    llm = get_llm()
    sql_intent = intent["sql_intent"]

    prompt = SQL_GENERATION_PROMPT.format(
        columns=", ".join(columns),
        intent_json=json.dumps(sql_intent),
    )

    msg = llm.invoke([HumanMessage(content=prompt)])
    sql = clean_sql(msg.content)

    # 🔒 SAFETY: Enforce ORDER BY for max/min aggregations
    agg = sql_intent.get("aggregation")
    limit = sql_intent.get("limit", 0)

    if agg in ["max", "min"] and limit:
        direction = "DESC" if agg == "max" else "ASC"

        # rebuild SQL safely
        metric = sql_intent["metrics"][0]
        dim = sql_intent["dimensions"][0]

        sql = f"""
        SELECT {dim}, {agg.upper()}({metric}) AS value
        FROM sales
        GROUP BY {dim}
        ORDER BY value {direction}
        LIMIT {limit};
        """.strip()

    return sql



def run_sql(con: duckdb.DuckDBPyConnection, sql: str) -> list[dict]:
    try:
        res = con.execute(sql).fetchdf()
        return res.to_dict(orient="records")
    except Exception as e:
        # Return error as a row so validator can explain
        return [{"error": str(e), "sql": sql}]
