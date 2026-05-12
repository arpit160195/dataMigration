from validators.base_validator import BaseValidator
from utils.query_builder import checksum_query
from utils.hash_utils import normalize_result

class ChecksumValidator(BaseValidator):
    def __init__(self, source_conn, target_conn, table, columns):
        self.source_conn = source_conn
        self.target_conn = target_conn
        self.table = table
        self.columns = columns

    def validate(self):
        src_hash = normalize_result(self.source_conn.execute(checksum_query(self.table, self.columns)))
        tgt_hash = normalize_result(self.target_conn.execute(checksum_query(self.table, self.columns)))
        assert src_hash == tgt_hash, f"Checksum mismatch: {src_hash} != {tgt_hash}"