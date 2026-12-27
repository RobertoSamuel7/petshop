from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from app.database import obter_sessao
from app.models import Cliente, Loja
from app.schemas import ClienteCriar, ClienteLer

router = APIRouter(prefix='/lojas/{loja_id}/clientes', tags=['clientes'])

Sessao = Annotated[Session, Depends(obter_sessao)]

@router.post("", response_model=ClienteLer, status_code=201)
def cadastrar_cliente(loja_id: int, dados: ClienteCriar, sessao: Sessao):
    if sessao.get(Loja, loja_id) is None:
        raise HTTPException (404, 'Loja não encontrada')

    cliente = Cliente(loja_id=loja_id, **dados.model_dump())
    sessao.add(cliente)

    try:
        sessao.commit()
    except IntegrityError:
        sessao.rollback()
        raise HTTPException(409, 'CPF já cadastrado nesta loja.')

    return cliente

@router.get("", response_model=list[ClienteLer])
def listar_clientes(loja_id: int, sessao: Sessao):
    consulta = select(Cliente).where(Cliente.loja_id == loja_id).order_by(Cliente.nome)
    return sessao.scalars(consulta).all()