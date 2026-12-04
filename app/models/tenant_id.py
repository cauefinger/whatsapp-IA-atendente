from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey


# CONCEITO MIXIN: é só uma coluna, não é uma tabela 
# Não cria, só aponta o id de determinada empresa

class TenantMixin:
    tenant_id: Mapped[str] = mapped_column(ForeignKey("tenants.id"), index=True)