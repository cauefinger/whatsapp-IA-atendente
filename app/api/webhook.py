from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import PlainTextResponse
from app.core.config import settings
'''
-------------- PORTA DE ENTRADA PARA A API DA META ---------------------

'''

router = APIRouter()


@router.get("/")
def verificar_webhook(
    mode: str = Query(alias="hub.mode"),
    token: str = Query(alias="hub.verify_token"),
    challenge: str = Query(alias="hub.challenge"),
):
    if mode == "subscribe" and token == settings.whatsapp_verify_token:
        return PlainTextResponse(challenge)

    raise HTTPException(status_code=403, detail="token inválido")


@router.post("/")

