from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import obter_sessao
from app.models import Servico, ServicoPreco
from app.schemas import PrecoLer, PrecoCriar, PrecoAlterar

router = APIRouter(prefix='/lojas/{loja_id}/servicos/{servico_id}/precos', tags=['precos'])

Sessao = Annotated[Session, Depends(obter_sessao)]

def conferir_servico(loja_id: int, servico_id: int, sessao: Session):
    servico = sessao.get(Servico, servico_id)
    if servico is None or servico.loja_id != loja_id:
        raise HTTPException(404, 'Serviço não encontrado')

@router.post("", response_model=PrecoLer, status_code=201)
def cadastrar_preco(loja_id: int, servico_id: int, dados: PrecoCriar, sessao: Sessao):
    conferir_servico(loja_id, servico_id, sessao)

    preco = ServicoPreco(loja_id=loja_id, servico_id=servico_id, **dados.model_dump())
    sessao.add(preco)
    try:
        sessao.commit()
    except IntegrityError:
        sessao.rollback()
        raise HTTPException(409, 'Já existe um preço para essa espécie e porte.')
    return preco

@router.get("", response_model=list[PrecoLer])
def listar_precos(loja_id: int, servico_id: int, sessao: Sessao):
    conferir_servico(loja_id, servico_id, sessao)

    consulta = (
        select(ServicoPreco)
        .where(ServicoPreco.loja_id == loja_id, ServicoPreco.servico_id == servico_id)
        .order_by(ServicoPreco.especie, ServicoPreco.porte)
    )
    return sessao.scalars(consulta).all()

@router.patch("/{preco_id}", response_model=PrecoLer)
def alterar_preco(
    loja_id: int, servico_id: int, preco_id: int, dados: PrecoAlterar, sessao: Sessao):
        preco = sessao.get(ServicoPreco, preco_id)
        if preco is None or preco.loja_id != loja_id or preco.servico_id != servico_id:
             raise HTTPException(404, 'Preço não encontrado')

        for campo, valor in dados.model_dump(exclude_none=True).items():
             setattr(preco, campo, valor)

        sessao.commit()
        return preco
