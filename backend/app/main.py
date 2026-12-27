from fastapi import FastAPI
from app.clientes import router as clientes_router

app = FastAPI(title='Pet Shop')

app.include_router(clientes_router)

@app.get('/saude')
def verificar_saude():
    return {'situacao': 'ok'}