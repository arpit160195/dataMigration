from validators.count_validator import CountValidator
from validators.checksum_validator import ChecksumValidator


def test_user_table(source_conn, target_conn):
    table = "users"
    columns = ["id", "name"]

    CountValidator(source_conn, target_conn, table).validate()
    ChecksumValidator(source_conn, target_conn, table, columns).validate()
