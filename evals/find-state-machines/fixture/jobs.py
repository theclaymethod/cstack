"""Background job transitions; invalid actions are rejected before any write."""
from enum import Enum


class Stage(Enum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"


EDGES = {
    (Stage.QUEUED, "start"): Stage.RUNNING,
    (Stage.RUNNING, "complete"): Stage.DONE,
    (Stage.RUNNING, "fail"): Stage.FAILED,
    (Stage.FAILED, "retry"): Stage.QUEUED,
}


class Job:
    def __init__(self):
        self.stage = Stage.QUEUED

    def act(self, event):
        self.stage = EDGES[(self.stage, event)]
