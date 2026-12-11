# TODO (próximos passos imediatos)

# 1. [OK]
# 2. Configurar a conexão com o banco de dados (SessionLocal).
# 3. Criar um script para cadastrar o negócio fictício (tenant inicial).
# 4. Implementar o armazenamento de conversas e mensagens.
# 5. Utilizar o wamid para evitar mensagens duplicadas.
# 6. Implementar o envio de respostas pelo WhatsApp, começando com um sistema de eco que devolve a mensagem recebida.
# 7. Implementar uma fila de processamento assíncrono com ARQ, mantendo o webhook rápido.
# 8. Implementar o worker.
# 9. Implementar o LLMProvider com Groq.
# 10. Substituir o sistema de eco pelas respostas geradas pelo modelo, inicialmente sem RAG.
# 11. Habilitar a extensão vector.
# 12. Criar a tabela de trechos.
# 13. Implementar a ingestão de documentos, gerando embeddings.
# 14. Implementar a busca vetorial.
# 15. Implementar a geração de respostas com contexto, completando o RAG.
# 16. Implementar o fallback: quando o RAG não encontrar a resposta, a IA informa que não tem essa informação e indica um telefone de contato (depende do RAG pronto).
