from sqlalchemy import BigInteger, Integer, Text, String, JSON, DateTime, ForeignKey, func, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.infrastructure.databases.database import Base

class Content(Base):
    __tablename__ = "contents"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    submodule_id: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("submodules.id", ondelete="CASCADE"), nullable=True)
    title_content: Mapped[str] = mapped_column(Text, nullable=False)
    minimal_score: Mapped[int] = mapped_column(Integer, default=75)
    asset_bundle_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    description: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    scenario: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), onupdate=func.now())

    submodule = relationship("Submodule", back_populates="contents")

    __table_args__ = (
        Index("contents_subModuleId_index", "submodule_id"),
        Index("contents_createdAt_updatedAt_index", "created_at", "updated_at"),
    )

    def __repr__(self):
        return f"<Content id={self.id} title={self.title_content[:20]}>"
