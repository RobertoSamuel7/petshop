from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, PastDate

class ClienteCriar(BaseModel):
    nome: str = Field(min_length=1)
    telefone: str = Field(min_length=1)
    cpf: str | None = None
    email: str | None = None
    data_nascimento: PastDate | None = Field(default=None, examples=['1990-05-20'])

class ClienteLer(ClienteCriar):
    model_config = ConfigDict(from_attributes=True)

    id: int
    loja_id: int
    criado_em: datetime