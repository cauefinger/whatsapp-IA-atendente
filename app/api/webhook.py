from fastapi import APIRouter, HTTPException, Query, Request, Depends
from fastapi.responses import PlainTextResponse
from app.core.config import settings
import logging
from app.postgres import get_db
from sqlalchemy.orm import Session
from app.models.mensagem import Mensagem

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

async def receber_mensagem(request: Request, db: Session = Depends(get_db)):

    dados = await request.json()                          
    logger.info("Payload recebido: %s", dados)

    value = dados["entry"][0]["changes"][0]["value"]    # extraindo json

    if "messages" not in value:
        return {"status": "ignorado"}

    msg = value["messages"][0]

    if msg["type"] != "text":
        return {"status": "ignorado"}

    phone_number_id  = value["metadata"]["phone_number_id"]
    nome_cliente     = value.get("contacts", [{}])[0].get("profile", {}).get("name", "")
    telefone_cliente = msg["from"]
    wamid            = msg["id"] # denominação do whatsapp para WhatsApp Message ID WAMID
    texto            = msg["text"]["body"]

    logger.info("De %s (%s): %s", nome_cliente, telefone_cliente, texto)  # json extraido 


                            # comparar uma mensagem (message) da META com a do meu sistema
    mesagem_existente = db.query(Mensagem).filter(Mensagem.wamid == wamid) 
    
    if mesagem_existente:
        return {"status": "ignorado"}

    


    return {"status":"ok"}