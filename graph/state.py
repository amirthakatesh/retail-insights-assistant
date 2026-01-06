from typing import Any, Dict, List, Optional, TypedDict

class GraphState(TypedDict, total=False):
    question: str
    df_columns: List[str]

    # agent artifacts
    intent: Dict[str, Any]
    sql: str
    rows: List[Dict[str, Any]]

    answer: str
    error: Optional[str]

    # internal (non-LLM)
    _duckdb_con: Any
