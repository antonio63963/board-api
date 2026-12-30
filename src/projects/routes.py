from fastapi import APIRouter, Depends

from .schema import (
    ProjectCreateRequest,
    ProjectCreateResponse,
    ProjectPatchRequest,
    ProjectPatchResponse,
    project_id_path_schema,
    ProjectGetResponse,
)
from .service import ProjectServiceDeps

router = APIRouter(prefix="/v1/projects", tags=["projects"])


@router.post(
    "/",
    response_model=ProjectCreateResponse,
    status_code=201,
)
async def create_project(
    data: ProjectCreateRequest,
    service: ProjectServiceDeps,
):
    print("============POST===============")
    res = await service.create(data)
    return ProjectCreateResponse(
        id=res.id,
        name=res.name,
    )


@router.get(
    "/{project_id}",
    response_model=ProjectGetResponse,
    description="Получает проект по его id",
)
async def get_project(
    project_id: project_id_path_schema,
    service: ProjectServiceDeps,
):
    project = await service.get_project_by_id(project_id)
    return ProjectGetResponse(
        id=project.id,
        name=project.name,
        description=project.description,
        key=project.key,
    )


@router.patch(
    "/{project_id}",
    response_model=ProjectPatchResponse,
)
async def update_project(
    project_id: project_id_path_schema,
    service: ProjectServiceDeps,
    data: ProjectPatchRequest,
):
    project = await service.update(project_id, data)
    return ProjectPatchResponse(
        id=project.id,
        key=project.key,
        name=project.name or "",
        description=project.description or "",
    )
@router.delete(
    "/{project_id}",
    description='Удаляет проект по id',
    status_code=204,
)
async def delete_project(
    project_id: project_id_path_schema,
    service: ProjectServiceDeps,
):
     await service.delete_one(project_id)
     return {"status_code": 204}

