from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import obter_sessao
from app.models import Cliente, Pet
from app.schemas import PetCriar, PetLer

router = APIRouter(prefix='/lojas/{loja_id}/clientes/{cliente_id}/pets', tags=['pets'])

Sessao = Annotated[Session, Depends(obter_sessao)]

def conferir_cliente(loja_id: int, cliente_id: int, sessao: Session):
    cliente = sessao.get(Cliente, cliente_id)
    if cliente is None or cliente.loja_id != loja_id:
        raise HTTPException(404, 'Cliente não encontrado')

@router.post("", response_model=PetLer, status_code=201)
def cadastrar_pet(loja_id: int, cliente_id: int, dados: PetCriar, sessao: Sessao):
    conferir_cliente(loja_id, cliente_id, sessao)

    pet = Pet(loja_id=loja_id, cliente_id=cliente_id, **dados.model_dump())
    sessao.add(pet)
    sessao.commit()
    return pet

@router.get("", response_model=list[PetLer])
def listar_pets(loja_id: int, cliente_id: int, sessao: Sessao):
    conferir_cliente(loja_id, cliente_id, sessao)

    consulta = (
        select(Pet)
        .where(Pet.loja_id == loja_id, Pet.cliente_id == cliente_id)
        .order_by(Pet.nome)
    )
    return sessao.scalars(consulta).all()