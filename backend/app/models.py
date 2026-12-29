from datetime import datetime, date, time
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

class Servico(Base):
    __tablename__ = 'servico'
    __table_args__ = (
        UniqueConstraint('loja_id', 'nome', name='uq_servico_loja_nome'),
        UniqueConstraint('loja_id', 'id', name='uq_servico_loja_id'),
        CheckConstraint('limpeza_min >= 0', name='ck_servico_limpeza'),
        CheckConstraint(
            "tipo_recurso IN ('banheira', 'mesa_tosa')",
            name='ck_servico_tipo_recurso',
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column(ForeignKey('loja.id'))
    nome: Mapped[str] = mapped_column(Text)
    tipo_recurso: Mapped[str | None] = mapped_column(Text)
    limpeza_min: Mapped[int] = mapped_column(server_default="10")
    ativo: Mapped[bool] = mapped_column(server_default="true")
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

class ServicoPreco(Base):
    __tablename__ = 'servico_preco'
    __table_args__ = (
        ForeignKeyConstraint(
                ['loja_id', 'servico_id'],
                ['servico.loja_id', 'servico.id'],
                name='fk_servico_preco_servico'
            ),
        UniqueConstraint('servico_id', 'especie', 'porte', name='uq_servico_preco'),
        CheckConstraint("especie IN ('cao', 'gato')", name='ck_servico_preco_especie'),
        CheckConstraint("porte IN ('grande', 'medio', 'pequeno')", name='ck_servico_preco_porte'),
        CheckConstraint(
            'duracao_min > 0', name='ck_servico_preco_duracao'
        ),
        CheckConstraint(
            'preco >= 0', name='ck_servico_preco_valor'
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column()
    servico_id: Mapped[int] = mapped_column()
    especie: Mapped[str] = mapped_column(Text)
    porte: Mapped[str] = mapped_column(Text)
    duracao_min: Mapped[int] = mapped_column()
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2))


class Funcionario(Base):
    __tablename__ = 'funcionario'
    __table_args__ = (
        UniqueConstraint('loja_id', 'id', name='uq_funcionario_loja_id'),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column(ForeignKey('loja.id'))
    nome: Mapped[str] = mapped_column(Text)
    ativo: Mapped[bool] = mapped_column(server_default='true')
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

class Recurso(Base):
    __tablename__ = 'recurso'
    __table_args__ = (
        UniqueConstraint('loja_id', 'nome', name='uq_recurso_loja_nome'),
        UniqueConstraint('loja_id', 'id', name='uq_recurso_loja_id'),
        CheckConstraint("tipo IN ('banheira', 'mesa_tosa')", name='ck_recurso_tipo'),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column(ForeignKey('loja.id'))
    nome: Mapped[str] = mapped_column(Text)
    ativo: Mapped[bool] = mapped_column(server_default='true')
    tipo: Mapped[str] = mapped_column(Text)

class FuncionarioServico(Base):
    __tablename__ = 'funcionario_servico'
    __table_args__ = (
        ForeignKeyConstraint(
            ['loja_id', 'servico_id'],
            ['servico.loja_id', 'servico.id'],
            name='fk_funcionario_servico_servico'
        ),
        ForeignKeyConstraint(
            ['loja_id', 'funcionario_id'],
            ['funcionario.loja_id', 'funcionario.id'],
            name='fk_funcionario_servico_funcionario'
        ),
    )

    funcionario_id: Mapped[int] = mapped_column(primary_key=True)
    servico_id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column()

class Turno(Base):
    __tablename__ = 'turno'
    __table_args__ = (
        ForeignKeyConstraint(
            ['loja_id', 'funcionario_id'],
            ['funcionario.loja_id', 'funcionario.id'],
            name='fk_turno_funcionario'
        ),
        CheckConstraint("dia_semana BETWEEN 0 AND 6", name="ck_turno_dia_semana"),
        CheckConstraint("fim > inicio", name="ck_turno_horario"),
        UniqueConstraint('funcionario_id', 'dia_semana', 'inicio', name='uq_turno_funcionario_dia_inicio')
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column()
    funcionario_id: Mapped[int] = mapped_column()
    dia_semana: Mapped[int] = mapped_column()
    inicio: Mapped[time] = mapped_column()
    fim: Mapped[time] = mapped_column()

class Bloqueio(Base):
    __tablename__ = 'bloqueio'
    __table_args__ = (
        ForeignKeyConstraint(
            ['loja_id', 'funcionario_id'],
            ['funcionario.loja_id', 'funcionario.id'],
            name='fk_bloqueio_funcionario'
        ),
        CheckConstraint("fim > inicio", name="ck_bloqueio_periodo"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    loja_id: Mapped[int] = mapped_column(ForeignKey('loja.id'))
    funcionario_id: Mapped[int | None] = mapped_column()
    inicio: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )
    fim: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )
    motivo: Mapped[str | None] = mapped_column(Text)