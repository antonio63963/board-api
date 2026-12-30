import logging
from typing import Annotated

from fastapi import Depends, HTTPException

from core.my_errors import MyHttpExceptions
from projects.model import Project
from projects.repository import ProjectRepository, ProjectRepositoryDeps
from projects.schema import ProjectCreateRequest, ProjectPatchRequest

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
            return await self.repo.save(project)

        except Exception as e:
            logger.error(e, exc_info=True)
            raise MyHttpExceptions.server_error()

    async def update(self, project_id: int, data: ProjectPatchRequest) -> Project:
        try:
            updated_project = await self.repo.update(
                project_id,
                data.to_update_dict(),
            )
        except Exception as e:
            logger.error(e, exc_info=True)
            raise MyHttpExceptions.server_error()

        if updated_project is None:
            raise MyHttpExceptions.not_found("Project not found")
        return updated_project

    async def delete_one(self, project_id: int) -> None:
        try:
            updated_id = await self.repo.delete_one(project_id)
        except Exception as e:
            logger.info(e, exc_info=True)
            raise MyHttpExceptions.server_error()

        if updated_id is None:
            raise MyHttpExceptions.not_found("Project not found")


ProjectServiceDeps = Annotated[
    ProjectService,
    Depends(get_project_service),
]
