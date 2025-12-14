# models.py
import simpy


class Bug:
    def __init__(self, id_, arrival_time):
        self.id = id_
        self.arrival = arrival_time
        self.start = None
        self.end = None
        self.service_time = None


class BugQueue:
    """Simple wrapper around simpy.Store for FIFO behavior."""

    def __init__(self, env):
        self.env = env
        self.store = simpy.Store(env)

    def put(self, item):
        return self.store.put(item)

    def get(self):
        return self.store.get()

    def length(self):
        return len(self.store.items)
