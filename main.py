from config.settings import SOURCE_DB, TARGET_DB
from db.connectors.base_connector import connect
from validators.record_count_validation import validate_record_count
from validators.checksum_validation import validate_checksum
from validators.data_comparison_validation import compare_sample_data
from validators.null_check_validation import validate_no_nulls


src = get_connection(SOURCE_DB)
tgt = get_connection(TARGET_DB)

validate_record_count(src.cursor(), tgt.cursor(), "students")
validate_checksum(src.cursor(), tgt.cursor(), "students")
compare_sample_data(src.cursor(), tgt.cursor(), "students", 2)
validate_no_nulls(tgt.cursor(), "students", "id")

src.close()
tgt.close()
