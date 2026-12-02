# === Stage 11: Теги ===
# Project: RunningLog
from datetime import date

class Run:
    def __init__(self, run_id, date, distance, time, shoe):
        self.run_id = run_id
        self.date = date
        self.distance = distance
        self.time = time
        self.shoe = shoe
        self.tags = []

    def add_tag(self, tag):
        if tag not in self.tags:
            self.tags.append(tag)
        return self

    def remove_tag(self, tag):
        if tag in self.tags:
            self.tags.remove(tag)
        return self

    def has_tag(self, tag):
        return tag in self.tags

    def get_runs_by_tag(self, tag, runs):
        result = []
        for run in runs:
            if run.has_tag(tag):
                result.append(run)
        return result
