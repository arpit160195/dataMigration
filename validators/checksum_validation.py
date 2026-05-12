import hashlib
from utils.logger_utils import logger

def generate_checksum(rows):
    md5 = hashlib.md5()

    for row in sorted(rows):
        md5.update(str(row).encode())

    return md5.hexdigest()


def validate_checksum(src_cursor, tgt_cursor, table):

    src_cursor.execute(f"SELECT * FROM {table}")
    tgt_cursor.execute(f"SELECT * FROM {table}")

    src_checksum = generate_checksum(src_cursor.fetchall())
    tgt_checksum = generate_checksum(tgt_cursor.fetchall())

    assert src_checksum == tgt_checksum, \
        f"Checksum mismatch for {table}"

    logger.info(f"[PASS] Checksum validated for {table}")
