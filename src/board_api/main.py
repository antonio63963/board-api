import logging
import sys

import uvicorn
from pathlib import Path as FilePath
from fastapi import FastAPI, Request, Response, HTTPException, Query, Body
from fastapi.openapi.docs import get_swagger_ui_html
from pydantic import ValidationError
from starlette.responses import JSONResponse
from starlette.staticfiles import StaticFiles

from src.core.my_errors import MyHttpExceptions
from src.core.settings import Settings, get_settings

from projects import routes as project_router
from tasks import routes as task_router


def create_app() -> FastAPI:
    settings = get_settings()
    new_app = FastAPI(
        docs_url=None,
        title=settings.app.name,
        description="API приложения аналога Jira",
        version="1.0.0",
        openapi_tags=[
            {
                "name": "Project",
                "description": "Управление проектами",
            },
            {
                "name": "Task",
                "description": "Управление задачами",
            },
        ],
    )
    new_app.state.settings = settings

    new_app.include_router(project_router.router)
    new_app.include_router(task_router.router)
    return new_app


app = create_app()

static_dir = FilePath(__file__).resolve().parent.parent / "static" / "swagger-ui"
app.mount("/static/swagger-ui", StaticFiles(directory=static_dir), name="swagger-ui")


@app.exception_handler(ValidationError)
async def pydantic_validation_handler(request: Request, exc: ValidationError):
    return JSONResponse(status_code=422, content={"detail": exc.errors()})


@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url or "/openapi.json",
        title=f"{app.title} - Swagger UI",
        swagger_js_url="/static/swagger-ui/swagger-ui-bundle.js",
        swagger_css_url="/static/swagger-ui/swagger-ui.css",
        swagger_favicon_url="/static/swagger-ui/favicon-32x32.png",
    )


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
