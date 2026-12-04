from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer


class TenantID(Base):
    id: Mapped[str] = mapped_column(primary_key=True)