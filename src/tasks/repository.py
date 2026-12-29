from typing import Annotated

from fastapi import Depends


class TaskRepository:
    def __init__(self):
        pass

    def get_task_by_id(self, task_id: int):

        return task_id


def get_task_repository() -> TaskRepository:
    return TaskRepository()


TaskRepositoryDependency = Annotated[
    TaskRepository,
    Depends(get_task_repository),
]
