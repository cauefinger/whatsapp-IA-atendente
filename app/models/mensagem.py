from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, ForeignKey, Text, func, DateTime
from datetime import datetime
from app.models.tenant_id import TenantMixin
    
class Mensagem(Base, TenantMixin):

    __tablename__ = "mensagem"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    conversa_id: Mapped[str] = mapped_column(ForeignKey("conversa.id"), index=True)
    texto: Mapped[str] = mapped_column(Text)

    wamid: Mapped[str | None] = mapped_column(String(255), unique=True)
    remetente: Mapped[str] = mapped_column(String(20))
    criada_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Pegar uma mensagem WAMID enviada na hora e comparar com o WAMID salvo no banco