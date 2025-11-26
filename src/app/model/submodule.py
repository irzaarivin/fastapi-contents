from sqlalchemy import BigInteger, Text, Index, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.infrastructure.databases.database import Base
from typing import List

class Submodule(Base):
    __tablename__ = "submodules"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    module_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("modules.id", ondelete="CASCADE"), nullable=True)
    title: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    module = relationship("Module", back_populates="submodules")
    contents: Mapped[List["Content"]] = relationship("Content", back_populates="submodule", cascade="all, delete-orphan")

    __table_args__ = (
        Index("submodules_moduleId_index", "module_id"),
        Index("submodules_createdAt_updatedAt_index", "created_at", "updated_at"),
    )

    def __repr__(self):
        return f"<Submodule id={self.id} title={self.title}>"