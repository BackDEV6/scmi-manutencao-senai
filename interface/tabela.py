from tkinter import ttk


class TabelaEquipamentos(ttk.Frame):
    """Tabela de visualização dos equipamentos cadastrados."""

    COLUNAS = (
        "codigo_patrimonio", "nome", "setor", "status"
    )

    def __init__(self, master):
        super().__init__(master, style="Card.TFrame")
        self.tree = ttk.Treeview(
            self,
            columns=self.COLUNAS,
            show="headings",
            selectmode="browse"
        )
        configuracoes = {
            "codigo_patrimonio": ("Código", 125),
            "nome": ("Equipamento", 190),
            "setor": ("Setor", 130),
            "status": ("Status", 130),
        }
        for coluna, (titulo, largura) in configuracoes.items():
            self.tree.heading(coluna, text=titulo)
            self.tree.column(coluna, width=largura, minwidth=90, anchor="w")

        barra = ttk.Scrollbar(self, orient="vertical",
                              command=self.tree.yview)
        self.tree.configure(yscrollcommand=barra.set)
        self.tree.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

    def definir_registros(self, registros):
        self.tree.delete(*self.tree.get_children())
        for registro in registros:
            identificador = registro.get("id")
            if identificador is None:
                # Para dados demonstrativos sem ID, usa o código como identificador.
                identificador = registro.get("codigo_patrimonio")
            self.tree.insert(
                "",
                "end",
                iid=str(identificador),
                values=(
                    registro.get("codigo_patrimonio", ""),
                    registro.get("nome", ""),
                    registro.get("setor", ""),
                    registro.get("status", ""),
                )
            )
