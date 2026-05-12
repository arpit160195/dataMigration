import psycopg2
from db.connectors.base_connector import BaseConnector


class PostgresConnector(BaseConnector):
    def __init__(self, config):
        self.config = config
        self.conn = None

    def connect(self):
        self.conn = psycopg2.connect(
            host=self.config["host"],
            user=self.config["user"],
            password=self.config["password"],
            database=self.config["database"],
            port=self.config["port"]
        )
        return self.conn

    def execute(self, query):
        with self.conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()
