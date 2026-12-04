from app.models.base import Base
from sqlalchemy.orm import mapped_column, Mapped
from app.models.tenant_id import TenantMixin
from sqlalchemy import ForeignKey, String, DateTime, UniqueConstraint
from datetime import datetime

class Conversa(Base, TenantMixin):

    __tablename__ = "Conversa"
    
    __table_args__ = (UniqueConstraint("tenant_id", "telefone_cliente"),)
    id: Mapped[str] = mapped_column(unique=True)
    tenant_id: Mapped[str] = mapped_column(ForeignKey("tenant.id"))
    telefone_cliente: Mapped[str] = mapped_column(String[20])
    nome_cliente: Mapped[str] = mapped_column(String[100])
    criada_em: Mapped[datetime] = mapped_column
    ultima_mensagem_em: Mapped[datetime] = mapped_column