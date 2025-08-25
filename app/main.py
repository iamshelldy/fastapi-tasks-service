import asyncio
from contextlib import asynccontextmanager
import logging

from asyncpg import ConnectionDoesNotExistError, CannotConnectNowError
from fastapi import FastAPI, Request, status
from starlette.responses import JSONResponse

from app.config import setup_logging, generate_config_file_if_does_not_exists
from app.db import ENGINE
from app.models import Base
from app.tasks.router import router as tasks_router


logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()

    generate_config_file_if_does_not_exists()

    retries = 10
    delay = 3

    logger.info(f"Waiting {delay}s for the database to be ready...")
    await asyncio.sleep(delay)

    for i in range(retries):
        try:
            async with ENGINE.begin() as conn:
                logger.info("Initializing database")
                await conn.run_sync(Base.metadata.create_all)
            break
        except (CannotConnectNowError, ConnectionRefusedError):
            logger.warning(f"Database not ready, retrying in {delay}s...")
            await asyncio.sleep(delay)
    else:
        raise RuntimeError("Cannot connect to the database")

    try:
        yield
    finally:
        logger.info("Closing database")
        await ENGINE.dispose()


app = FastAPI(lifespan=lifespan)


@app.exception_handler(OSError)
@app.exception_handler(ConnectionDoesNotExistError)
async def db_exception_handler(request: Request, exc):
    logger.error(f"Database connection error: {exc}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal Server Error"},
    )


app.include_router(tasks_router)
