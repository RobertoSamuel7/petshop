import { useEffect, useState } from "react"
import Precos from "./Precos"

const ENDERECO = "/lojas/1/servicos"
const RECURSOS = { banheira: "Banheira", mesa_tosa: "Mesa de tosa" }

function Servicos() {
  const [servicos, setServicos] = useState([])
  const [erro, setErro] = useState("")
  const [selecionado, setSelecionado] = useState(null)

  useEffect(() => {
    async function buscarServicos() {
      try {
        const resposta = await fetch(ENDERECO)
        if (!resposta.ok) throw new Error("Falha na API")
        setServicos(await resposta.json())
      } catch (falha) {
        console.error(falha)
        setErro("Não foi possível carregar os serviços.")
      }
    }

    buscarServicos()
  }, [])

  async function cadastrar(evento) {
    evento.preventDefault()
    const formulario = evento.currentTarget
    const dados = Object.fromEntries(new FormData(formulario))

    const resposta = await fetch(ENDERECO, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...dados, tipo_recurso: dados.tipo_recurso || null }),
    })

    if (!resposta.ok) {
      setErro(
        resposta.status === 409
          ? "Já existe um serviço com esse nome."
          : "Não foi possível cadastrar o serviço."
      )
      return
    }

    const novo = await resposta.json()
    setServicos([...servicos, novo])
    setErro("")
    formulario.reset()
  }

  async function alternarAtivo(servico) {
    const resposta = await fetch(`${ENDERECO}/${servico.id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ativo: !servico.ativo }),
    })

    if (!resposta.ok) {
      setErro("Não foi possível alterar o serviço.")
      return
    }

    const atualizado = await resposta.json()
    setServicos(servicos.map((s) => (s.id === atualizado.id ? atualizado : s)))
    setErro("")
  }

  return (
    <main>
      <h1>Serviços</h1>

      <form onSubmit={cadastrar}>
        <input name="nome" placeholder="Nome do serviço" required />
        <select name="tipo_recurso" defaultValue="">
          <option value="">Não usa equipamento</option>
          <option value="banheira">Banheira</option>
          <option value="mesa_tosa">Mesa de tosa</option>
        </select>
        <button>Cadastrar</button>
      </form>

      {erro && <p className="erro">{erro}</p>}

      <table>
        <thead>
          <tr>
            <th>Nome</th>
            <th>Usa</th>
            <th>Limpeza</th>
            <th>Situação</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {servicos.map((servico) => (
            <tr key={servico.id}>
            <td>
                <button className="link" onClick={() => setSelecionado(servico)}>
                  {servico.nome}
                </button>
             </td>
              <td>{RECURSOS[servico.tipo_recurso] ?? "Nada"}</td>
              <td>{servico.limpeza_min} min</td>
              <td>{servico.ativo ? "Ativo" : "Inativo"}</td>
              <td>
                <button className="link" onClick={() => alternarAtivo(servico)}>
                  {servico.ativo ? "Desativar" : "Ativar"}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
        {selecionado && <Precos key={selecionado.id} servico={selecionado} />}
    </main>
  )
}

export default Servicos