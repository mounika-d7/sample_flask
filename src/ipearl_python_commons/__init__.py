from abc import ABC, abstractmethod
from contextlib import asynccontextmanager

import uvicorn
from aiohttp import ClientSession
from fastapi import APIRouter, Depends, FastAPI
from starlette.middleware import Middleware

from ipearl_python_commons.common_context import http_client_session
from ipearl_python_commons.middleware.auth_middleware import AuthAsgiMiddleware
from ipearl_python_commons.middleware.track_req_middleware import TrackRequestMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with ClientSession() as session:
        app.state.http_client_session = session
        yield
        await session.close()


class BaseService(ABC):
    """
    BaseService is an abstract base class for building FastAPI services with a standardized structure.

    Attributes:
        api_router (APIRouter): The API router for registering endpoints with a common prefix and dependencies.

    Methods:
        setup_routes():
            Abstract method that must be implemented by subclasses to register service-specific routes.

        get_app():
            Creates and configures a FastAPI application instance, adds middleware, health route, and includes the API router.

        start(host: str = "127.0.0.1", port: int = 8080):
            Starts the FastAPI application using Uvicorn on the specified host and port.
    """

    def __init__(self):
        self.internal_api_router = APIRouter(
            prefix="/internal",
            dependencies=[Depends(lambda request: http_client_session.set(request.app.state.http_client_session))],
            tags=["Internal"],
        )
        self.public_api_router = APIRouter(
            prefix="/public",
            dependencies=[Depends(lambda request: http_client_session.set(request.app.state.http_client_session))],
            tags=["Public"],
        )

    @abstractmethod
    def setup_routes(self):
        error_message = "Services must implement setup_routes method"
        raise NotImplementedError(error_message)

    async def _health(self):
        return {"status": "ok"}

    def get_app(self):
        app = FastAPI(
            lifespan=lifespan,
            middleware=[
                Middleware(TrackRequestMiddleware),
                Middleware(AuthAsgiMiddleware),
            ],
        )
        app.add_api_route("/health", self._health, methods=["GET"], tags=["Health"])
        self.setup_routes()
        app.include_router(self.internal_api_router)
        app.include_router(self.public_api_router)
        return app

    def start(self, host: str = "127.0.0.1", port: int = 8080):
        app = self.get_app()
        uvicorn.run(app, host=host, port=port)
