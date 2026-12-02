from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

class Tenant(Base):

    id: Mapped[str] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column()
    numero_telefone_id: Mapped[str] = mapped_column(String(100))
    telefone_contato: Mapped[str] = mapped_column(String(20))   