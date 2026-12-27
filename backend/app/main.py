from fastapi import FastAPI

app = FastAPI(title='Pet Shop')

@app.get('/saude')
def verificar_saude():
    return {'situacao': 'ok'}