import { useEffect, useState } from "react"

const NOMES = {
    cao: "Cão",
    gato: "Gato",
    pequeno: "Pequeno",
    medio: "Médio",
    grande: "Grande",
}

function formatarPreco(valor) {
  return Number(valor).toLocaleString("pt-BR", { style: "currency", currency: "BRL" })
}

function Precos({ servico }) {
    const [precos, setPrecos] = useState([])
    const [erro, setErro] = useState("")
    const endereco = `/lojas/1/servicos/${servico.id}/precos`

    useEffect(() => {
        async function buscarPrecos() {
            try{
                const resposta = await fetch(endereco)
                if (!resposta.ok) throw new Error('Falha na API')
                    setPrecos(await resposta.json())
            } catch (falha) {
                console.error(falha)
                setErro("Não foi possível carregar os preços.")
            }
        }
        buscarPrecos()
    }, [endereco])

    async function cadastrar(evento) {
        evento.preventDefault()
        const formulario = evento.currentTarget
        const dados = Object.fromEntries(new FormData(formulario))

        const resposta = await fetch(endereco, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(dados),
        })

        if (!resposta.ok) {
            setErro('Não foi possível cadastrar o preço.')
            return
        }

        const novo = await resposta.json()
        setPrecos([...precos, novo])
        setErro("")
        formulario.reset()
    }

    return (
        <section>
            <h2>precos de {servico.nome}</h2>
            <form onSubmit={cadastrar}>
                
                <select name="especie" defaultValue="" required>
                <option value="" disabled>Espécie</option>
                <option value="cao">Cão</option>
                <option value="gato">Gato</option>
                </select>
                <select name="porte" defaultValue="" required>
                <option value="" disabled>Porte</option>
                <option value="pequeno">Pequeno</option>
                <option value="medio">Médio</option>
                <option value="grande">Grande</option>
                </select>
                <input name="duracao_min" type="number" min="1" placeholder="Duração (min)" required />
                <input name="preco" type="number" min="0" step="0.01" placeholder="Preço" required />
               
                <button>Adicionar</button>
            </form>

            {erro && <p className='erro'>{erro}</p>}

                  <table>
                    <thead>
                    <tr>
                        <th>Espécie</th>
                        <th>Porte</th>
                        <th>Duração</th>
                        <th>Preço</th>
                    </tr>
                    </thead>
                    <tbody>
                    {precos.map((preco) => (
                        <tr key={preco.id}>
                        <td>{NOMES[preco.especie]}</td>
                        <td>{NOMES[preco.porte]}</td>
                        <td>{preco.duracao_min} min</td>
                        <td>{formatarPreco(preco.preco)}</td>
                        </tr>
                    ))}
                    </tbody>
                </table>
        </section>
    )
}

export default Precos