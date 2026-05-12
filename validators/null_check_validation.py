from utils.logger_utils import logger

def validate_no_nulls(cursor, table, column):
    query = f"SELECT COUNT(*) FROM {table} WHERE {column} IS NULL"
    cursor.execute(query)

    count = cursor.fetchone()[0]

    assert count == 0, \
        f"NULL values found in {table}.{column}"

    logger.info(f"[PASS] No NULL values in {table}.{column}")