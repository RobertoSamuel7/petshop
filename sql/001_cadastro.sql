CREATE TABLE IF NOT EXISTS loja (
    id SERIAL PRIMARY KEY,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    cnpj TEXT UNIQUE,
    espera_maxima_min INTEGER NOT NULL DEFAULT 30 CHECK (espera_maxima_min >= 0),
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS cliente (
    id SERIAL PRIMARY KEY,
    loja_id INTEGER NOT NULL REFERENCES loja(id),
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    cpf TEXT,
    email TEXT,
    data_nascimento DATE,
    inativado_em TIMESTAMPTZ,
    anonimizado_em TIMESTAMPTZ,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_cliente_cpf UNIQUE (loja_id, cpf),
    CONSTRAINT uq_cliente_loja_id UNIQUE (loja_id, id)
);

CREATE TABLE IF NOT EXISTS pet (
    id SERIAL PRIMARY KEY,
    loja_id INTEGER NOT NULL REFERENCES loja(id),
    cliente_id INTEGER NOT NULL,
    nome TEXT NOT NULL,
    especie TEXT NOT NULL CHECK (especie IN ('cao', 'gato')),
    porte TEXT NOT NULL CHECK (porte IN ('grande', 'medio', 'pequeno')),
    raca TEXT,
    sexo TEXT,
    observacoes TEXT,
    peso NUMERIC(10,2),
    data_nascimento DATE,
    nascimento_estimado BOOLEAN NOT NULL DEFAULT FALSE,
    situacao TEXT NOT NULL DEFAULT 'ativo' CHECK (situacao IN ('ativo', 'inativo', 'falecido')),
    situacao_em TIMESTAMPTZ,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT fk_pet_cliente FOREIGN KEY (loja_id, cliente_id) REFERENCES cliente (loja_id, id)
);