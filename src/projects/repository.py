import logging
import traceback
from typing import Annotated

from fastapi import Depends
from sqlalchemy import delete, update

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

    async def update(self, project_id: int, project: dict) -> Project | None:
        if not project:
            raise MyHttpExceptions.not_valid("Project is not valid")
        try:
            stmt = (
                update(Project)
                .where(Project.id == project_id)
                .values(project)
                .returning(Project)
            )
            result = await self.db_session.execute(stmt)
            updated_project = result.scalar_one_or_none()

            if updated_project is None:
                return None

            await self.db_session.commit()
            return updated_project
        except Exception as e:
            await self.db_session.rollback()
            raise

    async def delete_one(self, project_id: int) -> int | None:
        stmt = delete(Project).where(Project.id == project_id).returning(Project.id)
        try:
            result = await self.db_session.execute(stmt)
            deleted_id = result.scalar_one_or_none()
            print("<<<<RESULT DEL:", result, "DELETED:", deleted_id)

            if deleted_id is None:
                return None

            await self.db_session.commit()
            return deleted_id
        except Exception as e:
            await self.db_session.rollback()
            raise


def get_project_repository(db_session: DbSessionDependency) -> ProjectRepository:
    print("get_project_repository")
    return ProjectRepository(db_session=db_session)


ProjectRepositoryDeps = Annotated[
    ProjectRepository,
    Depends(get_project_repository),
]
