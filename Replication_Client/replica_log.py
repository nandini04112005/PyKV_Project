import os

class ReplicaLog:
    def __init__(self, filename="replica.aof"):
        self.filename = filename
        if not os.path.exists(self.filename):
            open(self.filename, "w").close()

    def log(self, command):
        with open(self.filename, "a") as f:
            f.write(command + "\n")
