# TODO (próximos passos imediatos)
# 1. Implementar o endpoint POST /webhook para receber o JSON da Meta e registrar no log.
# 2. Configurar a conexão com o banco de dados (SessionLocal) e criar um script para cadastrar o negócio fictício (tenant inicial).
# 3. Implementar o armazenamento de conversas e mensagens, utilizando o wamid para evitar mensagens duplicadas.
# 4. Implementar o envio de respostas pelo WhatsApp, começando com um sistema de eco que devolve a mensagem recebida.
# 5. Implementar uma fila de processamento assíncrono com ARQ e um worker, mantendo o webhook rápido.
# 6. Implementar o LLMProvider com Groq e substituir o sistema de eco pelas respostas geradas pelo modelo, inicialmente sem RAG.
# 7. Implementar a ingestão de documentos, habilitando a extensão vector, criando a tabela de trechos e gerando embeddings.
# 8. Implementar a busca vetorial e a geração de respostas com contexto, completando o RAG.
# 9. Implementar o fallback: quando o RAG não encontrar a resposta, a IA informa que não tem essa informação e indica um telefone de contato (depende do RAG pronto).