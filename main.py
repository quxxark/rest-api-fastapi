import logging
from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI
from api.v1.endpoints import claims, health
from core.config import settings


logging.basicConfig(
    level=settings.LOG_LEVEL.upper(),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(
        "Starting %s v%s",
        settings.APP_TITLE,
        settings.APP_VERSION,
    )
    yield
    logger.info(
        "Shutting down %s",
        settings.APP_TITLE,
    )

app = FastAPI(
    title=settings.APP_TITLE,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.include_router(claims.router, prefix="/claims", tags=["claims"])
app.include_router(health.router, prefix="/health", tags=["health"])

def run():
    if settings.DEBUG:
        uvicorn.run(
            "main:app",
            host=settings.HOST,
            port=settings.PORT,
            reload=True,
            log_level=settings.LOG_LEVEL.lower(),
        )
    else:
        uvicorn.run(
            app,
            host=settings.HOST,
            port=settings.PORT,
            log_level=settings.LOG_LEVEL.lower(),
        )

if __name__ == "__main__":
    run()
