def count_query(table, condition=""):
    return f"SELECT COUNT(*) FROM {table} {condition}"

def checksum_query(table, columns, condition=""):
    cols = " || ".join(columns)
    return f"SELECT MD5 (STRING_AGG({cols, ''})) FROM {table} {condition}"