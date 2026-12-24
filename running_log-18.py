# === Stage 18: Статусы записей ===
# Project: RunningLog
from enum import Enum


class RunStatus(str, Enum):
    """Статусы жизненного цикла пробежки с допустимыми переходами."""

    PLANNED = "planned"
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ARCHIVED = "archived"

    def __str__(self):
        return self.value


TRANSITIONS = {
    RunStatus.PLANNED: {RunStatus.SCHEDULED},
    RunStatus.SCHEDULED: {RunStatus.IN_PROGRESS, RunStatus.CANCELLED},
    RunStatus.IN_PROGRESS: {RunStatus.COMPLETED, RunStatus.CANCELLED},
    RunStatus.COMPLETED: {RunStatus.ARCHIVED},
    RunStatus.ARCHIVED: set(),
}


def is_transition_allowed(from_status, to_status):
    return to_status in TRANSITIONS.get(from_status, set())


def next_possible_statuses(status):
    return sorted(TRANSITIONS.get(status, set()), key=lambda s: s.value)
