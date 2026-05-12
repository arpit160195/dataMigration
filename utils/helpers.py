def safe_execute(cursor, query):
    try:
        cursor.execute(query)
        return cursor.fetchall()
    except Exception as e:
         raise Exception(f"Query failed: {query} - {e}")