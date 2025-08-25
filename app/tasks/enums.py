from enum import Enum


class TaskStatus(Enum):
    """
    Enum representing the task statuses.
    """

    TODO = "создано"
    IN_WORK = "в работе"
    DONE = "завершено"
