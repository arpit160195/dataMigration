from utils.logger_utils import logger

def validate_record_count(src_cursor, tgt_cursor, table_name):

    src_cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    tgt_cursor.execute(f"SELECT COUNT(*) FROM {table_name}")

    src_count = src_cursor.fetchone()[0]
    tgt_count = tgt_cursor.fetchone()[0]

    assert src_count == tgt_count, \
        f"Count mismatch for {table_name}: {src_count} != {tgt_count}"

    logger.info(f"[PASS] Record count matched for {table_name}")