# SCMI - Sistema de Controle de Manutenção Industrial

Aplicação desktop em Python/Tkinter com persistência SQLite, organizada em módulos.

## Estrutura do projeto

```text
scmi-manutencao-senai/
├── main.py
├── interface/
│   ├── app.py
│   ├── formulario.py
│   └── tabela.py
├── database/
│   └── conexao.py
├── models/
│   └── equipamento.py
├── dao/
│   └── equipamento_dao.py
├── INTEGRACAO_BACKEND.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Requisitos

- Python 3.10 ou superior recomendado.
- Tkinter instalado com o Python.
- SQLite já incluído na biblioteca padrão do Python.

Não é necessário instalar pacote externo para o banco SQLite.

## Executar

Na raiz do projeto:

```bash
python main.py
```

Na primeira execução, o sistema cria automaticamente `database/scmi.db`
e a tabela `equipamentos`.

## Funcionalidades

- Cadastrar equipamentos.
- Listar equipamentos cadastrados.
- Pesquisar localmente por código de patrimônio ou setor.
- Atualizar equipamento selecionado.
- Excluir equipamento selecionado com confirmação.
- Validar campos obrigatórios, status e código de patrimônio duplicado.

## Divisão modular

- `interface/`: interface gráfica e eventos Tkinter.
- `models/`: classe de domínio `Equipamento`.
- `database/`: conexão e criação da estrutura SQLite.
- `dao/`: comandos SQL e operações CRUD.
- `main.py`: inicialização e injeção do DAO na interface.

## Testes automatizados\n\nExecute `python -m unittest discover -s tests -v` para testar cadastro, listagem, atualização, exclusão, busca e código duplicado.\n\n## Banco de dados

O arquivo `database/scmi.db` é criado localmente e ignorado pelo Git.
Cada integrante terá seu próprio arquivo de banco local. Não versionem
o arquivo `.db`; compartilhem o código que cria e manipula o banco.

## Atenção ao requisito da atividade

A versão original do documento da atividade menciona MySQL. Este pacote foi
integrado com SQLite conforme a opção solicitada nesta conversa. Confirmem
com o professor se a substituição do SGBD foi autorizada.
