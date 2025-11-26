from typing import List
from sqlalchemy import String, DateTime, Index, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.infrastructure.databases.database import Base

class Module(Base):
    __tablename__ = "modules"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    submodules: Mapped[List["Submodule"]] = relationship("Submodule", back_populates="module", cascade="all, delete-orphan")

    __table_args__ = (
        Index("modules_createdAt_updatedAt_index", "created_at", "updated_at"),
    )

    def __repr__(self) -> str:
        return f"OK {self.id} - {self.title}"