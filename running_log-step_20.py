# === Stage 20: История изменений ===
# Project: RunningLog
import datetime


class RunHistory:
    def __init__(self):
        self._changes = []

    def add(self, run, change_type, message):
        self._changes.append(
            {
                "run_id": id(run),
                "run": run,
                "change_type": change_type,
                "message": message,
                "date": datetime.datetime.now().isoformat(),
            }
        )

    def get_changes_for(self, run):
        return [c for c in self._changes if c["run"] is run]

    def get_changes_for_date(self, run, date):
        return [
            c
            for c in self.get_changes_for(run)
            if c["date"][:10] == date.isoformat()
        ]

    def get_changes_for_range(self, run, start, end):
        result = []
        for c in self.get_changes_for(run):
            if start <= c["date"] <= end:
                result.append(c)
        return result

    def get_changes_by_type(self, run, change_type):
        return [
            c
            for c in self.get_changes_for(run)
            if c["change_type"] == change_type
        ]

    def get_latest_change(self, run):
        changes = self.get_changes_for(run)
        if not changes:
            return None
        return max(changes, key=lambda c: c["date"])

    def get_all_changes(self):
        return list(self._changes)

    def clear(self):
        self._changes = []
