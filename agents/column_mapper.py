import re

def normalize_columns(columns):
    """
    Maps raw CSV columns to normalized snake_case
    """
    mapping = {}
    for col in columns:
        clean = col.lower()
        clean = re.sub(r"[^a-z0-9]+", "_", clean)
        clean = clean.strip("_")
        mapping[col] = clean
    return mapping
