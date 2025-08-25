import uuid
from datetime import datetime

from sqlalchemy import UUID, text, func
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import (Mapped, DeclarativeBase, declared_attr,
                            mapped_column)


class Base(AsyncAttrs, DeclarativeBase):
    __abstract__ = True

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4,
        server_default=text("gen_random_uuid()"), unique=True, nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    @declared_attr
    def __tablename__(cls) -> str:
        return cls.__name__.lower() + "s"
