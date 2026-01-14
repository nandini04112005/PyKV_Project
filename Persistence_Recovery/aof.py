import os

class AOF:
    def __init__(self, filename="data.aof"):
        self.filename = filename
        if not os.path.exists(self.filename):
            open(self.filename, "w").close()

    def log_set(self, key, value):
        with open(self.filename, "a") as f:
            f.write(f"SET {key} {value}\n")

    def log_delete(self, key):
        with open(self.filename, "a") as f:
            f.write(f"DELETE {key}\n")
