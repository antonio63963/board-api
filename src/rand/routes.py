import random

from fastapi import Query, APIRouter, HTTPException, Depends
from starlette.responses import JSONResponse

from rand.schema import RandQuery

router = APIRouter(prefix="/random")


@router.get("/", response_class=JSONResponse)
async def rand(
    query: RandQuery = Depends(),
):
    if rand_from > rand_to:
        raise HTTPException(400, "num from must be less than num to.")

    return {
        "result": random.randint(query.rand_from, query.rand_from),
    }
