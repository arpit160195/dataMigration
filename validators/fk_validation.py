from utils.logger_utils import logger

def validate_fk_integrity(cursor, child_table, parent_table, fk_column):

    query = f"""
        SELECT COUNT(*) FROM {child_table} c
        LEFT JOIN {parent_table} p
        ON c.{fk_column} = p.id
        WHERE p.id IS NULL;
    """

    cursor.execute(query)
    count = cursor.fetchone()[0]

    assert count == 0, \
        f"Orphan records found in {child_table}"

    logger.info(f"[PASS] FK integrity validated for {child_table}")
