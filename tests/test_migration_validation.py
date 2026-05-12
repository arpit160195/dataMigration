# import pytest
# from config.settings import SOURCE_DB, TARGET_DB
# from db.connectors.base_connector import get_connection
# from validators.checksum_validation import validate_checksum
# from validators.data_comparison_validation import compare_sample_data
# from validators.null_check_validation import validate_no_nulls
# from validators.record_count_validation import validate_record_count
#
# @pytest.fixture(scope="module")
# def db_connections():
#     src_conn = get_connection(SOURCE_DB)
#     tgt_conn = get_connection(TARGET_DB)
#     yield src_conn, tgt_conn
#     src_conn.close()
#     tgt_conn.close()
#
# def test_students_count(db_connections):
#     src_conn, tgt_conn = db_connections
#     validate_record_count(src_conn.cursor(),tgt_conn.cursor(),"students")
#
# def test_students_data_compare(db_connections):
#     src_conn, tgt_conn = db_connections
#     compare_sample_data(src_conn.cursor(),tgt_conn.cursor(),"students",1)
#
# def test_students_checksum(db_connections):
#     src_conn, tgt_conn = db_connections
#     validate_checksum(src_conn.cursor(),tgt_conn.cursor(),"students")
#
# def test_students_null_check_id(db_connections):
#     src_conn, tgt_conn = db_connections
#     validate_no_nulls(tgt_conn.cursor(),"students","id")
