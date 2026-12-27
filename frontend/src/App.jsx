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
  return (
    <main>
      <h1>Clientes</h1>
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