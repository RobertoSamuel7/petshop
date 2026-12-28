import { useState } from "react"

import Clientes from "./Clientes"
import Servicos from "./Servicos"

function App() {
  const [tela, setTela] = useState("clientes")

  return (
    <>
      <nav>
        <button
          className={tela === "clientes" ? "ativo" : ""}
          onClick={() => setTela("clientes")}
        >
          Clientes
        </button>
        <button
          className={tela === "servicos" ? "ativo" : ""}
          onClick={() => setTela("servicos")}
        >
          Serviços
        </button>
      </nav>

      {tela === "clientes" ? <Clientes /> : <Servicos />}
    </>
  )
}

export default App