import hashlib

from utils.logger_utils import logger

def generate_checksum(rows):
    md5 = hashlib.md5()

    for row in sorted(rows):
        md5.update(str(row).encode())

    return md5.hexdigest()

def compare_sample_data(src_cursor, tgt_cursor, table, limit):

    src_cursor.execute(f"SELECT * FROM {table} ORDER BY 1 LIMIT {limit}")
    tgt_cursor.execute(f"SELECT * FROM {table} ORDER BY 1 LIMIT {limit}")

    src_checksum = src_cursor.fetchall()
    tgt_checksum = tgt_cursor.fetchall()

    src_rows = generate_checksum(src_checksum)
    tgt_rows = generate_checksum(tgt_checksum)

    logger.info(f"For src {table} the total rows: {src_rows}")
    logger.info(f"For tgt {table} the total rows: {tgt_rows}")

    assert src_rows == tgt_rows, \
        f"Data mismatch detected for {table}"

    logger.info(f"[PASS] Sample comparison successful for {table}")