import logging
from typing import Annotated

from fastapi import Depends

from tasks.repository import TaskRepository, TaskRepositoryDependency

logger = logging.getLogger(__name__)


class TaskService:
    def __init__(self, task_repository: TaskRepository):
        self.repo = task_repository

    def get_task_by_id(self, task_id: int):
        try:
            return self.repo.get_task_by_id(task_id)
        except ValueError as e:
            logger.error(e)



def get_task_service(repo: TaskRepositoryDependency) -> TaskService:
    return TaskService(repo)

TaskServiceDependency = Annotated[
    TaskService,
    Depends(get_task_service),
]