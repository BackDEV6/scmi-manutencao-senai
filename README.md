# SCMI - Front-end (Integrante B)

Interface gráfica do Sistema de Controle de Manutenção Industrial, desenvolvida
em Python com Tkinter e separada em módulos.

## Estrutura

```text
scmi-manutencao-senai/
├── main.py
├── interface/
│   ├── __init__.py
│   ├── app.py
│   ├── formulario.py
│   └── tabela.py
├── INTEGRACAO_BACKEND.md
├── requirements.txt
└── .gitignore
```

## Executar

É necessário ter Python 3 instalado com Tkinter.

```bash
python main.py
```

A interface abre em modo de demonstração até que o DAO e o modelo sejam
conectados. Consulte `INTEGRACAO_BACKEND.md`.

## Funcionalidades da interface

- Formulário de equipamento: código, nome, setor e status.
- Tabela `ttk.Treeview`.
- Seleção de linha para preencher o formulário.
- Filtro local por código de patrimônio ou setor.
- Ações de salvar, atualizar e excluir preparadas para o DAO.
- Confirmação de exclusão e mensagens com `messagebox`.

## Divisão de responsabilidades

- Integrante B: interface Tkinter.
- Integrante A: conexão, entidade, DAO e persistência SQLite/MySQL conforme
  orientação do professor.
