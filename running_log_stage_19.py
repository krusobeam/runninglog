# === Stage 19: Смена статуса ===
# Project: RunningLog
from datetime import date


class RunningError(Exception):
    """Ошибка допустимости перехода статуса пробежки."""


class RunningStatus:
    START = "start"
    DONE = "done"
    CANCELLED = "cancelled"


class Run:
    def __init__(self, date, distance, time, shoe):
        self.date = date
        self.distance = distance
        self.time = time
        self.shoe = shoe
        self.status = RunningStatus.START

    def set_status(self, new_status, reason):
        if new_status not in (RunningStatus.START, RunningStatus.DONE, RunningStatus.CANCELLED):
            raise RunningError(f"Недопустимый статус: {new_status}")
        if self.status == RunningStatus.START and new_status == RunningStatus.START:
            raise RunningError("Статус не менялся")
        if self.status == RunningStatus.DONE and new_status == RunningStatus.CANCELLED:
            raise RunningError("Отменённую пробежку нельзя завершить")
        if self.status == RunningStatus.CANCELLED and new_status != RunningStatus.CANCELLED:
            raise RunningError("Отменённую пробежку нельзя завершить или перенести в начало")
        self.status = new_status
        self.reason = reason


def apply_status(run, new_status, reason):
    return run.set_status(new_status, reason)


if __name__ == "__main__":
    run = Run(date(2025, 1, 10), 5.0, 25 * 60, "Nike Pegasus")
    run.set_status(RunningStatus.DONE, "Отличная тренировка")
    print(run.status, run.reason)
