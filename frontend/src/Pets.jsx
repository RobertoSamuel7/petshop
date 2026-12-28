import { useEffect, useState } from "react"

const NOMES = {
    cao: "Cão",
    gato: "Gato",
    pequeno: "Pequeno",
    medio: "Médio",
    grande: "Grande",
}

function Pets({ cliente }) {
    const [pets, setPets] = useState([])
    const [erro, setErro] = useState("")
    const endereco = `/lojas/1/clientes/${cliente.id}/pets`

    useEffect(() => {
        async function buscarPets() {
            try{
                const resposta = await fetch(endereco)
                if (!resposta.ok) throw new Error('Falha na API')
                    setPets(await resposta.json())
            } catch (falha) {
                console.error(falha)
                setErro("Não foi possível carregar os pets.")
            }
        }
        buscarPets()
    }, [endereco])

    async function cadastrar(evento) {
        evento.preventDefault()
        const formulario = evento.currentTarget
        const dados = Object.fromEntries(new FormData(formulario))

        const resposta = await fetch(endereco, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ ...dados, raca: dados.raca || null }),
        })

        if (!resposta.ok) {
            setErro('Não foi possível cadastrar o pet.')
            return
        }

        const novo = await resposta.json()
        setPets([...pets, novo])
        setErro("")
        formulario.reset()
    }

    return (
        <section>
            <h2>Pets de {cliente.nome}</h2>
            <form onSubmit={cadastrar}>
                <input name="nome" placeholder="Nome do pet" required />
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
                <input name="raca" placeholder="Raça (opcional)" />
                <button>Adicionar</button>
            </form>

            {erro && <p className='erro'>{erro}</p>}

            <ul>
                {pets.map((pet) => (
                    <li key={pet.id}>
                        {pet.nome}: {NOMES[pet.especie]}, {NOMES[pet.porte]}
                    </li>
                ))}
            </ul>
        </section>
    )
}

export default Pets