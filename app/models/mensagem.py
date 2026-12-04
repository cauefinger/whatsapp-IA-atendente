from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, UniqueConstraint


    
class Mensagem(Base):

    __tablename__ = "mensagem"
    __table_args__ = ""

    id: Mapped[str] = mapped_column(String(10), primary_key=True)