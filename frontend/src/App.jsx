import { useEffect, useState } from "react";

function App() {
  const [clientes, setClientes] = useState([])
  const [erro, setErro] = useState("")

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
      {erro && <p>{erro}</p>}
      <ul>
        {clientes.map((cliente) => (
          <li key={cliente.id}>
            {cliente.nome} - {cliente.telefone}
          </li>
        ))}
      </ul>
    </main>
  )
}

export default App