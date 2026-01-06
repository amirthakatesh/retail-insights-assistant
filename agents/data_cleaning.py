import pandas as pd
import numpy as np
import re


def drop_header_like_rows(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drops rows that look like header rows accidentally included as data.
    Heuristic:
    - If a row has many values equal to column names (case-insensitive), drop it.
    """
    col_set = set(c.lower() for c in df.columns)

    def is_header_row(row):
        matches = 0
        for val in row.values:
            if isinstance(val, str) and val.lower().strip() in col_set:
                matches += 1
        return matches >= max(2, len(df.columns) // 3)

    mask = df.apply(is_header_row, axis=1)
    return df.loc[~mask].reset_index(drop=True)


def infer_and_cast_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Infers column data types based on values and column names.
    - Dates → datetime
    - Numeric-looking → float
    - Otherwise → string
    """
    for col in df.columns:
        series = df[col]

        # Skip empty columns
        if series.dropna().empty:
            continue

        col_lower = col.lower()

        # 1️⃣ Date detection (name + value based)
        if any(k in col_lower for k in ["date", "time", "day", "month", "year"]):
            parsed = pd.to_datetime(series, errors="coerce", infer_datetime_format=True)
            if parsed.notna().mean() > 0.6:
                df[col] = parsed
                continue

        # 2️⃣ Numeric detection
        # Skip numeric coercion for ID / code-like columns
        if any(k in col_lower for k in ["id", "code", "sku", "style"]):
            df[col] = series.astype(str).str.strip()
            continue

        cleaned = (
            series.astype(str)
            .str.replace(",", "", regex=False)
            .str.replace(r"[^\d.\-]", "", regex=True)
        )

        numeric = pd.to_numeric(cleaned, errors="coerce")
        if numeric.notna().mean() > 0.7:
            df[col] = numeric
            continue


        # 3️⃣ Fallback → string
        df[col] = series.astype(str).str.strip()

    return df


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = drop_header_like_rows(df)

    # Drop index-like columns
    for col in df.columns:
        if col.lower() in ["index", "unnamed: 0"]:
            df = df.drop(columns=[col])

    df = infer_and_cast_types(df)
    return df

