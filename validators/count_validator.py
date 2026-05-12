from validators.base_validator import BaseValidator
from utils.query_builder import count_query


class CountValidator(BaseValidator):
    def __init__(self, source_conn, target_conn, table):
        self.source_conn = source_conn
        self.target_conn = target_conn
        self.table = table

    def validate(self):
        source_count = self.source_conn.execute(count_query(self.table))[0][0]
        target_count = self.target_conn.execute(count_query(self.table))[0][0]
        assert source_count == target_count, f"Count mismatch: {source_count} != {target_count}"
