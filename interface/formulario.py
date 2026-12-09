import tkinter as tk
from tkinter import ttk


class FormularioEquipamento(ttk.Frame):
    """Componente visual responsável pelos campos do equipamento."""

    def __init__(self, master):
        super().__init__(master, style="Card.TFrame")
        self.variaveis = {
            "codigo_patrimonio": tk.StringVar(),
            "nome": tk.StringVar(),
            "setor": tk.StringVar(),
            "status": tk.StringVar(value="Operacional"),
        }
        self._criar_campos()

    def _criar_campos(self):
        campos = [
            ("Código de patrimônio", "codigo_patrimonio"),
            ("Nome do equipamento", "nome"),
            ("Setor", "setor"),
        ]
        for rotulo, chave in campos:
            ttk.Label(self, text=rotulo, background="white").pack(
                anchor="w", pady=(8, 4)
            )
            ttk.Entry(self, textvariable=self.variaveis[chave]).pack(
                fill="x", ipady=5
            )

        ttk.Label(self, text="Status", background="white").pack(
            anchor="w", pady=(8, 4)
        )
        ttk.Combobox(
            self,
            textvariable=self.variaveis["status"],
            values=("Operacional", "Em Manutenção", "Inativo"),
            state="readonly"
        ).pack(fill="x", ipady=4)

    def obter_dados(self):
        return {chave: variavel.get().strip()
                for chave, variavel in self.variaveis.items()}

    def preencher(self, dados):
        for chave, variavel in self.variaveis.items():
            variavel.set(str(dados.get(chave) or ""))

    def limpar(self):
        for chave, variavel in self.variaveis.items():
            variavel.set("Operacional" if chave == "status" else "")
