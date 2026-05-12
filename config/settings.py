import json
import os


def load_db_config():
    config_path = os.path.join(os.path.dirname(__file__), "db_config.json")
    print("Attempting to open config at:", os.path.abspath(config_path))

    with open(config_path) as f:
        return json.load(f)

    # with open("config/db_config.json") as f:
    #     return json.load(f)

CONFIG = load_db_config()
SOURCE_DB = CONFIG["source_db"]
TARGET_DB = CONFIG["target_db"]