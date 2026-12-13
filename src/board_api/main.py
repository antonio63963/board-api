import uvicorn
from fastapi import FastAPI, Request, Response, HTTPException, Query, Body

from posts import routes as posts_router
from rand import routes as rand_router

app = FastAPI()
app.include_router(posts_router.router)
app.include_router(rand_router.router)


class MyHttpExceptions:
    @staticmethod
    def bad_request() -> HTTPException:
        return HTTPException(
            status_code=400, detail="Ошибка клиента. Запрос не обработан."
        )

    @staticmethod
    def unauthorized() -> HTTPException:
        return HTTPException(status_code=401, detail="Не авторизован.")


@app.get("/auth")
async def root(response: Response):
    if False:
        raise MyHttpExceptions.unauthorized()
    response.status_code = 200
    return {"message": "Hello World"}


def main() -> None:
    uvicorn.run(
        "board_api.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
