from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import PlainTextResponse
from app.core.config import settings
import logging
from postgres import SessionLocal, sessionmaker


'''
-------------- PORTA DE ENTRADA PARA A API DA META ---------------------

'''

router = APIRouter()


logger = logging.getLogger("uvicorn.error")

@router.get("/webhook")
def verificar_webhook(
    mode: str = Query(alias="hub.mode"),
    token: str = Query(alias="hub.verify_token"),
    challenge: str = Query(alias="hub.challenge"),
):
    if mode == "subscribe" and token == settings.whatsapp_verify_token:
        return PlainTextResponse(challenge)

    raise HTTPException(status_code=403, detail="token inválido")


@router.post("/webhook")    
async def receber_mensagem(request: Request):
    dados = await request.json()                          # dados/conteudo
    logger.info("Payload recebido: %s", dados)


# estrair JSON e mandar para postgres





    return {"status":"ok"}