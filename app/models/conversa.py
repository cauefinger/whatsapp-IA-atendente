from app.models.base import Base
from sqlalchemy.orm import mapped_column, Mapped
from app.models.tenant_id import TenantMixin
from sqlalchemy import ForeignKey, String, DateTime, UniqueConstraint, func
from datetime import datetime

class Conversa(Base, TenantMixin):

    __tablename__ = "Conversa"
    __table_args__ = (UniqueConstraint("tenant_id", "telefone_cliente"),)

    id: Mapped[str] = mapped_column(primary_key=True)
    telefone_cliente: Mapped[str] = mapped_column(String(20))
    nome_cliente: Mapped[str] = mapped_column(String(100))
    criada_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    ultima_mensagem_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())    