from fastapi import HTTPException


class MyHttpExceptions:
    @staticmethod
    def bad_request(mess: str = "") -> HTTPException:
        return HTTPException(
            status_code=400,
            detail=f"Ошибка клиента. {mess if mess else 'Запрос не обработан.'}",
        )

    @staticmethod
    def not_found(message: str | None = None) -> HTTPException:
        return HTTPException(
            status_code=404,
            detail=message or "Not found.",
        )

    @staticmethod
    def unauthorized() -> HTTPException:
        return HTTPException(status_code=401, detail="Не авторизован.")

    @staticmethod
    def conflict(message: str | None) -> HTTPException:
        return HTTPException(
            status_code=409,
            detail=message or "Conflict.",
        )

    @staticmethod
    def not_valid(message: str | None = None) -> HTTPException:
        return HTTPException(
            status_code=422,
            detail=message or "Not valid.",
        )

    @staticmethod
    def server_error() -> HTTPException:
        return HTTPException(status_code=500, detail="Server Error.")
