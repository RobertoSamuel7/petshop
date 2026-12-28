from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, PastDate, field_validator
from typing import Literal
from decimal import Decimal

import re

class ClienteCriar(BaseModel):
    nome: str = Field(min_length=1)
    telefone: str = Field(min_length=1)
    cpf: str | None = None
    email: str | None = None
    data_nascimento: PastDate | None = Field(default=None, examples=['1990-05-20'])

    @field_validator('telefone')
    @classmethod
    def validar_telefone(cls, valor):
        numeros = re.sub(r"[^0-9]", "", valor)
        if not re.fullmatch(r"[1-9][1-9](9[0-9]{8}|[2-5][0-9]{7})", numeros):
            raise ValueError('Telefone inválido')
        return numeros

    @field_validator('cpf')
    @classmethod
    def validar_cpf(cls, valor):
        if not valor:
            return None
        numeros = re.sub(r"[^0-9]", "", valor)
        if len(numeros) != 11 or numeros == numeros[0] * 11:
            raise ValueError("CPF inválido")
        for tamanho in (9, 10):
            pesos = range(tamanho + 1, 1, -1)
            soma = sum(int(n) * peso for n, peso in zip(numeros, pesos))
            if soma * 10 % 11 % 10 != int(numeros[tamanho]):
                raise ValueError('CPF inválido')

        return numeros


class ClienteLer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    loja_id: int
    nome: str
    telefone: str
    cpf: str | None
    email: str | None
    data_nascimento: date | None
    criado_em: datetime

class PetCriar(BaseModel):
    nome: str = Field(min_length=1)
    especie: Literal['cao', 'gato']
    porte: Literal['grande', 'medio', 'pequeno']
    raca: str | None = None
    data_nascimento: PastDate | None = Field(default=None, examples=['2022-03-10'])
    nascimento_estimado: bool = False
    observacoes: str | None = None

class PetLer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    cliente_id: int
    nome: str
    especie: str
    porte: str
    raca: str | None
    data_nascimento: date | None
    nascimento_estimado: bool
    observacoes: str | None
    situacao: str


class ServicoCriar(BaseModel):
    nome: str = Field(min_length=1)
    tipo_recurso: Literal['banheira', 'mesa_tosa'] | None = None
    limpeza_min: int = Field(default=10, ge=0)

class ServicoLer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    tipo_recurso: str | None
    limpeza_min: int
    ativo: bool


class PrecoCriar(BaseModel):
    especie: Literal['cao', 'gato']
    porte: Literal['pequeno', 'medio', 'grande']
    duracao_min: int = Field(gt=0)
    preco: Decimal = Field(ge=0, max_digits=10, decimal_places=2)

class PrecoLer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    servico_id: int
    especie: str
    porte: str
    duracao_min: int
    preco: Decimal

class PrecoAlterar(BaseModel):
    duracao_min: int | None = Field(default=None, gt=0)
    preco: Decimal | None = Field(default=None, ge=0, max_digits=10, decimal_places=2)

class ServicoAlterar(BaseModel):
    limpeza_min: int | None = Field(default=None, ge=0)
    ativo: bool | None = None
