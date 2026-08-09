from fastapi import FastAPI

from todo_app.core.exception_handlers import register_error_handlers
from todo_app.features.users.transport.routers import router

app = FastAPI()

register_error_handlers(app)

app.include_router(router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8080, reload=True)
