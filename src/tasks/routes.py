import logging
from fastapi import APIRouter

from src.core.db import check_db, DbSessionDependency
from src.core.settings import SettingsDeps
from .schema import TaskResponse, TaskIdPath
from .service import TaskService, TaskServiceDependency

router = APIRouter(prefix="/v1/tasks", tags=["Tasks"])
logger = logging.getLogger(__name__)
# logger.setLevel(logging.INFO)
# logger.propagate = False  # не будем пробрасывать лог выше
# handler = logging.StreamHandler()
# handler.setFormatter(
#     logging.Formatter(
#         "***%(asctime)s | %(name)s | %(levelname)s | %(message)s",
#     )
# )
# logger.addHandler(handler)

@router.get(
    "/{task_id}",
    response_model=TaskResponse,
)
async def get_task(
    task_id: TaskIdPath,
    service: TaskServiceDependency,
    db_session: DbSessionDependency,
    settings: SettingsDeps,
) -> TaskResponse:
    logger.info(f"get task {task_id}")
    task = service.get_task_by_id(task_id)
    logger.warning("get task: %s", task)
    check_res = await check_db(db_session)
    logger.info('CHECK DB RESULT: %s', check_res)
    return TaskResponse(
        id=task,
        title="someTask",
        description="Some description",
    )
