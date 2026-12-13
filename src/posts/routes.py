from enum import Enum

from fastapi import Request, APIRouter, Query

router = APIRouter(
    prefix="/posts",
    tags=["posts"],
)


class SortOrder(str, Enum):
    asc = "asc"
    desc = "desc"


@router.get("/{user_id}/posts/{post_id}")
async def get_post(user_id: int, post_id: int):
    return {"user_id": user_id, "post_id": post_id}


# query params
@router.get("/")
async def get_users(
    limit: int = 10,
    offset: int = 0,
    tags: list[str] = Query([]),
    sort_order: SortOrder = SortOrder.desc,
):
    return {
        "limit": limit,
        "offset": offset,
        "tags": tags,
        "sort_order": sort_order,
    }


# body
@router.post("/")
async def create_post(
    request: Request,
    # body: dict = Body(),
):
    data = await request.json()
    return {"body": data}
