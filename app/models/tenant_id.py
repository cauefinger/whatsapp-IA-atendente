from app.models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, declarative_mixin
from sqlalchemy import String, Integer, ForeignKey


# CONCEITO MIXIN: é só uma coluna, não é uma tabela 
# Não cria, só aponta o id de determinada empresa

class TenantMixin:
    tenant_id: Mapped[str] = mapped_column(ForeignKey("tenants.id"), index=True)