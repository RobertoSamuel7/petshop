from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from app.database import obter_sessao
from app.models import Loja, Servico
from app.schemas import ServicoCriar, ServicoLer, ServicoAlterar

router = APIRouter(prefix='/lojas/{loja_id}/servicos', tags=['servicos'])

Sessao = Annotated[Session, Depends(obter_sessao)]

@router.post("", response_model=ServicoLer, status_code=201)
def cadastrar_servico(loja_id: int, dados: ServicoCriar, sessao: Sessao):
    if sessao.get(Loja, loja_id) is None:
        raise HTTPException (404, 'Loja não encontrada')

    servico =  Servico(loja_id=loja_id, **dados.model_dump())
    sessao.add(servico)

    try:
        sessao.commit()
    except IntegrityError:
        sessao.rollback()
        raise HTTPException(409, 'Serviço já cadastrado nesta loja.')
    return servico

@router.get("", response_model=list[ServicoLer])
def listar_servicos(loja_id: int, sessao: Sessao):
    consulta = select(Servico).where(Servico.loja_id == loja_id).order_by(Servico.nome)
    return sessao.scalars(consulta).all()

@router.patch("/{servico_id}", response_model=ServicoLer)
def alterar_servico(
    loja_id: int, servico_id: int, dados: ServicoAlterar, sessao: Sessao
):
    servico = sessao.get(Servico, servico_id)
    if servico is None or servico.loja_id != loja_id:
        raise HTTPException(404, 'Serviço não encontrado')

    for campo, valor in dados.model_dump(exclude_none=True).items():
        setattr(servico, campo, valor)

    sessao.commit()
    return servico

