from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.config import get_db_url


ENGINE = create_async_engine(get_db_url())
async_session = async_sessionmaker(ENGINE, expire_on_commit=False)
