class BaseConnector:
    def connect(self):
        raise NotImplementedError

    def execute(self, query):
        raise NotImplementedError
