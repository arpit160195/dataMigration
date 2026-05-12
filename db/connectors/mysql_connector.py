import pymysql
from db.connectors.base_connector import BaseConnector


class MySqlConnector(BaseConnector):
    def __init__(self, config):
        self.config = config
        self.conn = None

    def connect(self):
        self.conn = pymysql.connect(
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