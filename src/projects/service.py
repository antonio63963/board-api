import logging
from typing import Annotated

from fastapi import Depends

from core.my_errors import MyHttpExceptions
from projects.model import Project
from projects.repository import ProjectRepository, ProjectRepositoryDeps
from projects.schema import ProjectCreateRequest

logger = logging.getLogger(__name__)


def get_project_service(repo: ProjectRepositoryDeps):
    print("get_project_service")
    return ProjectService(repo)


class ProjectService:
    def __init__(self, project_repository: ProjectRepository):
        self.repo = project_repository

    async def get_project_by_id(self, project_id: int):
        try:
            project = await self.repo.get_project_by_id(project_id)
            print("<<<Project", project)
        except Exception as e:
            raise MyHttpExceptions.server_error()

        if project is None:
            raise MyHttpExceptions.not_found("Project not found")
        return project

    async def create(self, data: ProjectCreateRequest) -> Project:
        try:
            project = Project(
                key=data.key,
                name=data.name,
                description=data.description,
            )
            return await self.repo.create(project)

        except Exception as e:
            logger.error(e, exc_info=True)
            raise MyHttpExceptions.server_error()


ProjectServiceDeps = Annotated[
    ProjectService,
    Depends(get_project_service),
]
