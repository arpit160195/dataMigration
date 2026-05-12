import logging

def get_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filename="migration_validation.log",
        filemode="w"
    )
    return logging.getLogger()

logger = get_logger()