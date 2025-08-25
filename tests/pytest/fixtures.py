import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.main import app
from app.dependencies import get_session, get_uow
from app.models import Base
from app.tasks.models import Task
from app.uow import UnitOfWork

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
engine = create_async_engine(TEST_DATABASE_URL)
AsyncSession = async_sessionmaker(engine, expire_on_commit=False)


@pytest_asyncio.fixture(scope="function", autouse=True)
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


@pytest_asyncio.fixture(scope="function", autouse=True)
async def override_dependencies():
    async def override_get_uow():
        async with AsyncSession() as session:
            async with UnitOfWork(session) as uow:
                yield uow

    async def override_session():
        async with AsyncSession() as session:
            yield session

    app.dependency_overrides[get_uow] = override_get_uow
    # app.dependency_overrides[get_session] = override_session
    yield
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


async def setup_db_state(uow: UnitOfWork, *, tasks: list[dict] = None):
    """Создаёт записи в БД для конкретного теста"""
    tasks = tasks or []
    for t in tasks:
        await uow.tasks.create(**t)
    await uow.commit()
