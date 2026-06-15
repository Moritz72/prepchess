from prepchess.enums import SchedulerType
from prepchess.schedulers.fsrs_scheduler import FsrsScheduler

scheduler_registry = {SchedulerType.FSRS: FsrsScheduler()}

__all__ = ["scheduler_registry"]
