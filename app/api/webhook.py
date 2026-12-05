from fastapi import APIRouter

'''
-------------- PORTA DE ENTRADA PARA A API DA META ---------------------

'''

router = APIRouter()

@router.get("/webhook")
def verificar_webhook():
    pass