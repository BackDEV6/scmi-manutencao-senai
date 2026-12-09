import tkinter as tk
from tkinter import ttk, messagebox

from interface.formulario import FormularioEquipamento
from interface.tabela import TabelaEquipamentos


class AppManutencao(tk.Tk):
    """Interface gráfica do SCMI. Não contém comandos SQL."""

    STATUS_VALIDOS = ("Operacional", "Em Manutenção", "Inativo")

    def __init__(self, dao=None, equipamento_factory=None):
        super().__init__()
        self.dao = dao
        self.equipamento_factory = equipamento_factory
        self.registro_selecionado_id = None
        self.registros_cache = []

        self.title("SCMI - Sistema de Controle de Manutenção Industrial")
        self.geometry("1100x700")
        self.minsize(900, 600)
        self.configure(bg="#f3f5f8")

        self._configurar_estilo()
        self._construir_tela()

        if self.dao is None:
            self._mostrar_modo_demonstracao()
        else:
            self.carregar_equipamentos()

    def _configurar_estilo(self):
        estilo = ttk.Style(self)
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass
        estilo.configure("TFrame", background="#f3f5f8")
        estilo.configure("Card.TFrame", background="white")
        estilo.configure("TLabel", background="#f3f5f8", font=("Segoe UI", 10))
        estilo.configure("Titulo.TLabel", font=("Segoe UI", 19, "bold"),
                         foreground="#172033", background="#f3f5f8")
        estilo.configure("Subtitulo.TLabel", font=("Segoe UI", 10),
                         foreground="#667085", background="#f3f5f8")
        estilo.configure("CardTitle.TLabel", font=("Segoe UI", 12, "bold"),
                         foreground="#172033", background="white")
        estilo.configure("Treeview", rowheight=30, font=("Segoe UI", 9))
        estilo.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        estilo.configure("Primary.TButton", font=("Segoe UI", 9, "bold"),
                         padding=(13, 8))
        estilo.configure("TButton", padding=(10, 7))

    def _construir_tela(self):
        principal = ttk.Frame(self, padding=22)
        principal.pack(fill="both", expand=True)

        topo = ttk.Frame(principal)
        topo.pack(fill="x", pady=(0, 18))
        ttk.Label(topo, text="Sistema de Controle de Manutenção Industrial",
                  style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(topo, text="SCMI  •  Gerenciamento de equipamentos",
                  style="Subtitulo.TLabel").pack(anchor="w", pady=(4, 0))

        conteudo = ttk.Frame(principal)
        conteudo.pack(fill="both", expand=True)

        painel_form = ttk.Frame(conteudo, style="Card.TFrame", padding=18)
        painel_form.pack(side="left", fill="y", padx=(0, 14))
        painel_form.configure(width=330)
        painel_form.pack_propagate(False)

        ttk.Label(painel_form, text="Dados do equipamento",
                  style="CardTitle.TLabel").pack(anchor="w", pady=(0, 14))

        self.formulario = FormularioEquipamento(painel_form)
        self.formulario.pack(fill="x")

        botoes = ttk.Frame(painel_form, style="Card.TFrame")
        botoes.pack(fill="x", pady=(18, 0))
        ttk.Button(botoes, text="Salvar", style="Primary.TButton",
                   command=self.salvar).pack(fill="x", pady=4)
        ttk.Button(botoes, text="Atualizar",
                   command=self.atualizar).pack(fill="x", pady=4)
        ttk.Button(botoes, text="Excluir",
                   command=self.excluir).pack(fill="x", pady=4)
        ttk.Button(botoes, text="Limpar formulário",
                   command=self.limpar).pack(fill="x", pady=4)

        painel_lista = ttk.Frame(conteudo, style="Card.TFrame", padding=18)
        painel_lista.pack(side="left", fill="both", expand=True)

        ttk.Label(painel_lista, text="Equipamentos cadastrados",
                  style="CardTitle.TLabel").pack(anchor="w", pady=(0, 12))

        busca = ttk.Frame(painel_lista, style="Card.TFrame")
        busca.pack(fill="x", pady=(0, 12))
        ttk.Label(busca, text="Pesquisar por código ou setor:",
                  background="white").pack(side="left", padx=(0, 8))
        self.variavel_busca = tk.StringVar()
        entrada_busca = ttk.Entry(busca, textvariable=self.variavel_busca)
        entrada_busca.pack(side="left", fill="x", expand=True)
        entrada_busca.bind("<KeyRelease>", lambda _event: self.pesquisar())
        ttk.Button(busca, text="Limpar busca",
                   command=self.limpar_busca).pack(side="left", padx=(8, 0))

        self.tabela = TabelaEquipamentos(painel_lista)
        self.tabela.pack(fill="both", expand=True)
        self.tabela.tree.bind("<<TreeviewSelect>>", self._ao_selecionar)

        rodape = ttk.Frame(painel_lista, style="Card.TFrame")
        rodape.pack(fill="x", pady=(10, 0))
        self.rotulo_quantidade = ttk.Label(
            rodape, text="0 equipamento(s)", background="white"
        )
        self.rotulo_quantidade.pack(side="left")
        ttk.Button(rodape, text="Atualizar lista",
                   command=self.carregar_equipamentos).pack(side="right")

    def _mostrar_modo_demonstracao(self):
        messagebox.showinfo(
            "Modo de demonstração",
            "A interface foi aberta sem o Back-end.\n\n"
            "Os botões de cadastro, edição e exclusão serão ativados "
            "quando o DAO da dupla for conectado.",
            parent=self
        )

    @staticmethod
    def _valor(registro, campo, indice=None):
        """Lê dados de dicionários, objetos com atributos ou tuplas."""
        if isinstance(registro, dict):
            return registro.get(campo)
        if hasattr(registro, campo):
            return getattr(registro, campo)
        if indice is not None and isinstance(registro, (tuple, list)):
            try:
                return registro[indice]
            except IndexError:
                return None
        return None

    def _normalizar_registro(self, registro):
        return {
            "id": self._valor(registro, "id", 0),
            "codigo_patrimonio": self._valor(registro, "codigo_patrimonio", 1),
            "nome": self._valor(registro, "nome", 2),
            "setor": self._valor(registro, "setor", 3),
            "status": self._valor(registro, "status", 4),
        }

    def carregar_equipamentos(self):
        if self.dao is None:
            self.tabela.definir_registros([])
            return
        try:
            registros = self.dao.listar_todos()
            self.registros_cache = [self._normalizar_registro(r) for r in registros]
            self.pesquisar()
        except Exception as erro:
            messagebox.showerror(
                "Erro ao carregar equipamentos",
                f"Não foi possível carregar os registros.\n\nDetalhes: {erro}",
                parent=self
            )

    def pesquisar(self):
        termo = self.variavel_busca.get().strip().casefold()
        if not termo:
            filtrados = self.registros_cache
        else:
            filtrados = [
                r for r in self.registros_cache
                if termo in str(r.get("codigo_patrimonio") or "").casefold()
                or termo in str(r.get("setor") or "").casefold()
            ]
        self.tabela.definir_registros(filtrados)
        self.rotulo_quantidade.config(
            text=f"{len(filtrados)} equipamento(s) exibido(s)"
        )

    def limpar_busca(self):
        self.variavel_busca.set("")
        self.pesquisar()

    def _ao_selecionar(self, _event=None):
        selecionados = self.tabela.tree.selection()
        if not selecionados:
            return
        valores = self.tabela.tree.item(selecionados[0], "values")
        if not valores:
            return
        try:
            self.registro_selecionado_id = int(selecionados[0])
        except (ValueError, TypeError):
            self.registro_selecionado_id = selecionados[0]
        self.formulario.preencher({
            "codigo_patrimonio": valores[0],
            "nome": valores[1],
            "setor": valores[2],
            "status": valores[3],
        })

    def _obter_dados_formulario(self):
        dados = self.formulario.obter_dados()
        obrigatorios = ("codigo_patrimonio", "nome", "setor", "status")
        if any(not dados[campo].strip() for campo in obrigatorios):
            raise ValueError("Preencha todos os campos antes de continuar.")
        if dados["status"] not in self.STATUS_VALIDOS:
            raise ValueError("Selecione um status válido.")
        return dados

    def _criar_entidade(self, dados):
        if self.equipamento_factory is None:
            raise RuntimeError(
                "O modelo Equipamento ainda não foi conectado. "
                "Consulte INTEGRACAO_BACKEND.md."
            )
        return self.equipamento_factory(**dados)

    def salvar(self):
        if self.dao is None:
            self._avisar_backend_pendente()
            return
        try:
            dados = self._obter_dados_formulario()
            equipamento = self._criar_entidade(dados)
            self.dao.cadastrar(equipamento)
            messagebox.showinfo("Sucesso", "Equipamento cadastrado.", parent=self)
            self.limpar()
            self.carregar_equipamentos()
        except ValueError as erro:
            messagebox.showwarning("Verifique os dados", str(erro), parent=self)
        except Exception as erro:
            messagebox.showerror(
                "Erro ao cadastrar",
                f"Não foi possível cadastrar o equipamento.\n\n{erro}",
                parent=self
            )

    def atualizar(self):
        if self.dao is None:
            self._avisar_backend_pendente()
            return
        if self.registro_selecionado_id is None:
            messagebox.showwarning(
                "Seleção necessária", "Selecione um equipamento na tabela.",
                parent=self
            )
            return
        try:
            dados = self._obter_dados_formulario()
            dados["id"] = self.registro_selecionado_id
            equipamento = self._criar_entidade(dados)
            self.dao.atualizar(equipamento)
            messagebox.showinfo("Sucesso", "Equipamento atualizado.", parent=self)
            self.limpar()
            self.carregar_equipamentos()
        except ValueError as erro:
            messagebox.showwarning("Verifique os dados", str(erro), parent=self)
        except Exception as erro:
            messagebox.showerror(
                "Erro ao atualizar",
                f"Não foi possível atualizar o equipamento.\n\n{erro}",
                parent=self
            )

    def excluir(self):
        if self.dao is None:
            self._avisar_backend_pendente()
            return
        if self.registro_selecionado_id is None:
            messagebox.showwarning(
                "Seleção necessária", "Selecione um equipamento na tabela.",
                parent=self
            )
            return
        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            "Tem certeza de que deseja excluir o equipamento selecionado?",
            parent=self
        )
        if not confirmar:
            return
        try:
            self.dao.excluir(self.registro_selecionado_id)
            messagebox.showinfo("Sucesso", "Equipamento excluído.", parent=self)
            self.limpar()
            self.carregar_equipamentos()
        except Exception as erro:
            messagebox.showerror(
                "Erro ao excluir",
                f"Não foi possível excluir o equipamento.\n\n{erro}",
                parent=self
            )

    def limpar(self):
        self.formulario.limpar()
        self.registro_selecionado_id = None
        for item in self.tabela.tree.selection():
            self.tabela.tree.selection_remove(item)

    def _avisar_backend_pendente(self):
        messagebox.showwarning(
            "Back-end ainda não conectado",
            "A interface está pronta, mas precisa receber o EquipamentoDAO "
            "e a classe Equipamento do Integrante A.",
            parent=self
        )
