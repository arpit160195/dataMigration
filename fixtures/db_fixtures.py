import pytest
import json
from db.connectors.postgres_connector import PostgresConnector
from db.connectors.mysql_connector import MySqlConnector


@pytest.fixture(scope="session")
def db_config():
    with open("config/db_config.json") as f:
        return json.load(f)


@pytest.fixture(scope="session")
def source_conn(db_config):
    conn = MySqlConnector(db_config['source'])
    conn.connect()
    return conn


@pytest.fixture(scope="session")
def target_conn(db_config):
    conn = PostgresConnector(db_config['target'])
    conn.connect()
    return conn
