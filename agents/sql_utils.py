def clean_sql(sql: str) -> str:
    """
    Remove markdown formatting and normalize SQL
    """
    if not sql:
        return sql

    cleaned = sql.strip()

    # Remove markdown fences
    if cleaned.startswith("```"):
        cleaned = cleaned.replace("```sql", "")
        cleaned = cleaned.replace("```", "")

    # Remove trailing semicolons duplication
    cleaned = cleaned.strip()
    if not cleaned.endswith(";"):
        cleaned += ";"

    return cleaned
