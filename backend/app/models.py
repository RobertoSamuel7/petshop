from datetime import datetime, date
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, Text, UniqueConstraint, func, ForeignKey, Numeric, ForeignKeyConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class Loja(Base):
    __tablename__ = 'loja'
    __table_args__ = (
        UniqueConstraint('cnpj', name='uq_loja_cnpj'),
        CheckConstraint('espera_maxima_min >= 0', name='ck_loja_espera')
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(Text)
    telefone: Mapped[str] = mapped_column(Text)
    cnpj: Mapped[str | None] = mapped_column(Text)
    espera_maxima_min: Mapped[int] = mapped_column(server_default='30')
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

class Cliente(Base):
    __tablename__ = 'cliente'
    __table_args__ = (
        UniqueConstraint('loja_id', 'cpf', name='uq_cliente_loja_cpf'),
        UniqueConstraint('loja_id', 'id', name='uq_cliente_loja_id')
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column(ForeignKey('loja.id'))
    nome: Mapped[str] = mapped_column(Text)
    telefone: Mapped[str] = mapped_column(Text)
    cpf: Mapped[str | None] = mapped_column(Text)
    email: Mapped[str | None] = mapped_column(Text)
    data_nascimento: Mapped[date | None] = mapped_column()
    inativado_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    anonimizado_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

class Pet(Base):
    __tablename__= 'pet'
    __table_args__= (
        ForeignKeyConstraint(
            ['loja_id', 'cliente_id'],
            ['cliente.loja_id', 'cliente.id'],
            name='fk_pet_cliente'

        ),
        CheckConstraint("especie IN ('cao', 'gato')", name='ck_pet_especie'),
        CheckConstraint("porte IN ('grande', 'medio', 'pequeno')", name='ck_pet_porte'),
        CheckConstraint("situacao IN ('ativo', 'inativo', 'falecido')", name='ck_pet_situacao')
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column(ForeignKey('loja.id'))
    cliente_id: Mapped[int] = mapped_column()
    nome: Mapped[str] = mapped_column(Text)
    especie: Mapped[str] = mapped_column(Text)
    porte: Mapped[str] = mapped_column(Text)
    raca: Mapped[str | None] = mapped_column(Text)
    sexo: Mapped[str | None] = mapped_column(Text)
    observacoes: Mapped[str | None] = mapped_column(Text)
    peso: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    data_nascimento: Mapped[date | None] = mapped_column()
    nascimento_estimado: Mapped[bool] = mapped_column(server_default="false")
    situacao: Mapped[str] = mapped_column(Text, server_default='ativo')
    situacao_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())