from __future__ import annotations
import duckdb
import pandas as pd
from langgraph.graph import StateGraph, END

from graph.state import GraphState
from agents.query_agent import resolve_intent
from agents.data_agent import generate_sql, run_sql
from agents.validation_agent import validate_and_respond
from agents.column_mapper import normalize_columns

def build_graph():
    g = StateGraph(GraphState)

    def node_resolve(state: GraphState) -> GraphState:
        resolved = resolve_intent(state["question"])
        return {
            "intent": resolved
        }


    def node_extract(state: GraphState) -> GraphState:
        columns = state["df_columns"]
        sql = generate_sql(
            columns=columns,
            intent=state["intent"],
        )

        # DuckDB connection lives outside; we pass it via state in Streamlit runtime
        con = state["_duckdb_con"]  # injected
        rows = run_sql(con, sql)
        return {"sql": sql, "rows": rows}

    def node_validate(state: GraphState) -> GraphState:
        answer = validate_and_respond(
            question=state["question"],
            sql=state.get("sql", ""),
            rows=state.get("rows", []),
        )
        return {"answer": answer}

    g.add_node("resolve", node_resolve)
    g.add_node("extract", node_extract)
    g.add_node("validate", node_validate)

    g.set_entry_point("resolve")
    g.add_edge("resolve", "extract")
    g.add_edge("extract", "validate")
    g.add_edge("validate", END)

    return g.compile()

def prepare_duckdb_from_df(df: pd.DataFrame):
    mapping = normalize_columns(df.columns)
    df_renamed = df.rename(columns=mapping)

    con = duckdb.connect(database=":memory:")
    con.register("sales_df", df_renamed)
    con.execute("CREATE TABLE sales AS SELECT * FROM sales_df;")

    return con, mapping

