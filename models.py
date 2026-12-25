from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from base import Base


class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    title: Mapped[str] = mapped_column(
        String(255),
    )

    completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )
