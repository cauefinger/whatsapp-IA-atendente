# TODO (próximos passos imediatos)
# 1. [OK]
# 2. [OK]
# 3. [OK]
# 4. [OK]
# 5. [OK]   
# 6. Mover o redis_client do db.py para um arquivo próprio, app/cache.py, e ajustar o import no health.py.
# 7. Criar os models (tenant, conversa, mensagem, com tenant_id) em app/models.py, ligar o target_metadata no alembic/env.py e gerar a primeira migração.
# 8. Implementar o GET /webhook no app/api/webhook.py (verificação da Meta com WHATSAPP_VERIFY_TOKEN) e registrar a rota no main.py.
# 9. Implementar o fallback: quando o RAG não encontrar a resposta, a IA informa que não tem essa informação e indica um telefone de contato (depende do RAG pronto).