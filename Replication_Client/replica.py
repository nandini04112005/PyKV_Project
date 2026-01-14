from .replica_log import ReplicaLog

class Replica:
    def __init__(self):
        self.replica_log = ReplicaLog()

    def replicate(self, command):
        self.replica_log.log(command)
        print("Replicated:", command)
