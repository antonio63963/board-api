import logging
import traceback
from typing import Annotated

from fastapi import Depends

from core.db import DbSessionDependency
from core.my_errors import MyHttpExceptions
from projects.model import Project
from projects.schema import ProjectCreateRequest, ProjectPatchRequest

logger = logging.getLogger(__name__)


class ProjectRepository:
    def __init__(self, db_session: DbSessionDependency):
        self.db_session = db_session

    async def get_project_by_id(
        self,
        project_id: int,
    ) -> Project | None:
        return await self.db_session.get(Project, project_id)

    async def save(self, project: Project) -> Project:
        self.db_session.add(project)
        await self.db_session.commit()
        await self.db_session.refresh(project)
        return project


def get_project_repository(db_session: DbSessionDependency) -> ProjectRepository:
    print("get_project_repository")
    return ProjectRepository(db_session=db_session)


ProjectRepositoryDeps = Annotated[
    ProjectRepository,
    Depends(get_project_repository),
]
