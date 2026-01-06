import pandas as pd
import json
from agents.llm import get_llm
from langchain_core.messages import HumanMessage
from prompts.templates import GENERIC_SUMMARY_PROMPT


def profile_dataframe(df: pd.DataFrame) -> dict:
    profile = {}

    # Basic shape
    profile["rows"] = int(df.shape[0])
    profile["columns"] = int(df.shape[1])

    # Column types
    profile["dtypes"] = {
        col: str(dtype) for col, dtype in df.dtypes.items()
    }

    # Numeric summary
    numeric_cols = df.select_dtypes(include="number")
    if not numeric_cols.empty:
        profile["numeric_summary"] = (
            numeric_cols
            .describe()
            .round(2)
            .to_dict()
        )

    # Categorical summary
    categorical_cols = df.select_dtypes(include=["object", "category"])
    cat_summary = {}
    for col in categorical_cols.columns:
        cat_summary[col] = {
            "unique_values": int(df[col].nunique()),
            "top_values": (
                df[col]
                .value_counts()
                .head(3)
                .to_dict()
            )
        }

    if cat_summary:
        profile["categorical_summary"] = cat_summary

    # Date-like columns (best-effort)
    date_cols = []
    for col in df.columns:
        try:
            parsed = pd.to_datetime(df[col], errors="coerce")
            if parsed.notna().sum() > 0.5 * len(df):
                date_cols.append(col)
                profile[f"{col}_date_range"] = {
                    "min": str(parsed.min()),
                    "max": str(parsed.max())
                }
        except Exception:
            pass

    profile["date_columns_detected"] = date_cols

    return profile


def summarize_dataframe(df: pd.DataFrame) -> str:
    stats = profile_dataframe(df)

    llm = get_llm()
    prompt = GENERIC_SUMMARY_PROMPT.format(
        stats=json.dumps(stats, indent=2)
    )

    msg = llm.invoke([HumanMessage(content=prompt)])
    return msg.content.strip()
