from enum import Enum


class TaskStatus(str, Enum):
    """
    Enum representing the task statuses.
    """

    TODO = "создано"
    IN_WORK = "в работе"
    DONE = "завершено"


class LoggingLevel(str, Enum):
    """
    Enum representing the logging levels.
    """

    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
