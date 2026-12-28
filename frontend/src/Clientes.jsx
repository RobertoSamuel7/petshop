import { useEffect, useState } from "react";

import Pets from "./pets";

function formatarTelefone(telefone) {
  return telefone.replace(/^(\d{2})(\d{4,5})(\d{4})$/, "($1) $2-$3")
}

function Clientes() {
  const [clientes, setClientes] = useState([])
  const [erro, setErro] = useState("")
  const [selecionado, setSelecionado] = useState(null)

  useEffect(() =>{
    async function buscarClientes() {
      try {
        const resposta = await fetch('/lojas/1/clientes')
        if (!resposta.ok) throw new Error('Falha na API')
        setClientes(await resposta.json())
      } catch {
        setErro('Não foi possivel carregar os clientes.')
      }
    }

    buscarClientes()
  }, [])

async function cadastrar(evento) {
  evento.preventDefault()
  const formulario = evento.currentTarget
  const dados = Object.fromEntries(new FormData(formulario))

  const resposta = await fetch('/lojas/1/clientes', {
    method: 'POST',
    headers: { 'Content-type': 'application/json'},
    body: JSON.stringify({ ...dados, cpf: dados.cpf || null }),
  })

  if (resposta.status === 409) {
    setErro('CPF já cadastrado nesta loja.')
    return
  }
  if (!resposta.ok) {
    setErro('Não foi possível cadastrar. Confira os dados.')
    return
  }

  const novo = await resposta.json()
  setClientes([...clientes, novo].sort((a, b) => a.nome.localeCompare(b.nome)))
  setErro("")
  formulario.reset()
}

  return (
    <main>
      <h1>Clientes</h1>
      <form onSubmit={cadastrar}>
        <input name="nome" placeholder="Nome" required />
        <input name="telefone" placeholder="Telefone" required />
        <input name="cpf" placeholder="CPF (opcional)" />
        <button>Cadastrar</button>
      </form>
      {erro && <p className="erro">{erro}</p>}
            <table>
        <thead>
          <tr>
            <th>Nome</th>
            <th>Telefone</th>
            <th>Cliente desde</th>
          </tr>
        </thead>
        <tbody>
          {clientes.map((cliente) => (
            <tr key={cliente.id}>
              <td>
                <button className='link' onClick={() => setSelecionado(cliente)}>
                  {cliente.nome}
                </button>
              </td>
              <td>{formatarTelefone(cliente.telefone)}</td>
              <td>{new Date(cliente.criado_em).toLocaleDateString("pt-BR")}</td>
            </tr>
          ))}
        </tbody>
      </table>
      {selecionado && <Pets key={selecionado.id} cliente={selecionado} />}
    </main>
  )
}

export default Clientes