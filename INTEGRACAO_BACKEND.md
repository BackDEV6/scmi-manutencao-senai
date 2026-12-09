# Integração do Front-end com o Back-end

Este projeto contém somente a interface Tkinter. Não há SQL neste módulo.

## Contrato esperado do DAO

A classe recebida do Integrante A deve oferecer:

- `cadastrar(equipamento)`
- `listar_todos()` -> lista de objetos Equipamento, dicionários ou tuplas
- `atualizar(equipamento)`
- `excluir(id)`

A pesquisa por código ou setor é feita no Front-end filtrando a lista retornada por `listar_todos()`.
Se o DAO implementar uma busca específica, ela poderá ser utilizada posteriormente.

## Contrato esperado da entidade

A classe `Equipamento` deve aceitar os campos nomeados:

```python
Equipamento(
    codigo_patrimonio="MAQ-001",
    nome="Torno CNC Romi",
    setor="Usinagem",
    status="Operacional"
)
```

Para atualização, a interface também envia `id`:

```python
Equipamento(
    id=1,
    codigo_patrimonio="MAQ-001",
    nome="Torno CNC Romi",
    setor="Usinagem",
    status="Operacional"
)
```

Se o construtor do modelo for diferente, ajuste somente `_criar_entidade()` em
`interface/app.py` ou forneça uma função `equipamento_factory` compatível.

## Conectar no main.py

Depois que o Integrante A entregar as classes, altere `main.py`:

```python
from interface.app import AppManutencao
from database.conexao import ConexaoDB
from dao.equipamento_dao import EquipamentoDAO
from models.equipamento import Equipamento

def main():
    conexao = ConexaoDB()
    dao = EquipamentoDAO(conexao)
    app = AppManutencao(
        dao=dao,
        equipamento_factory=Equipamento
    )
    app.mainloop()

if __name__ == "__main__":
    main()
```

Os caminhos dos imports são exemplos: use os nomes de pastas e módulos definidos
pelo Integrante A.

## Como testar a interface antes do Back-end

Na raiz do projeto:

```bash
python main.py
```

A janela abrirá em modo de demonstração. O cadastro, atualização e exclusão
avisarão que o Back-end ainda não foi conectado. Isso é intencional.

## Observação sobre SQLite/MySQL

O documento original da atividade especifica MySQL e `mysql.connector`.
Se o professor autorizou SQLite, a implementação do Back-end poderá usar SQLite.
A interface não precisa ser modificada por causa dessa escolha, desde que o DAO
mantenha o contrato acima.
