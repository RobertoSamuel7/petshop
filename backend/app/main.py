from fastapi import FastAPI
from app.clientes import router as clientes_router
from app.pets import router as pets_router
from app.servicos import router as servicos_router
from app.precos import router as precos_router

app = FastAPI(title='Pet Shop')

app.include_router(clientes_router)
app.include_router(pets_router)
app.include_router(servicos_router)
app.include_router(precos_router)

@app.get('/saude')
def verificar_saude():
    return {'situacao': 'ok'}