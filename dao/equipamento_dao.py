import sqlite3

from models.equipamento import Equipamento


class EquipamentoDAO:
    """Acesso aos dados de equipamentos. A interface não executa SQL."""

    def __init__(self, conexao):
        self.conexao = conexao

    @staticmethod
    def _validar(equipamento):
        if not isinstance(equipamento, Equipamento):
            raise TypeError("O parâmetro deve ser uma instância de Equipamento.")
        campos = (
            equipamento.codigo_patrimonio,
            equipamento.nome,
            equipamento.setor,
            equipamento.status,
        )
        if not all(str(campo).strip() for campo in campos):
            raise ValueError("Todos os campos são obrigatórios.")
        status_validos = ("Operacional", "Em Manutenção", "Inativo")
        if equipamento.status not in status_validos:
            raise ValueError("Status inválido.")

    @staticmethod
    def _converter(linha):
        return Equipamento(
            id=linha["id"],
            codigo_patrimonio=linha["codigo_patrimonio"],
            nome=linha["nome"],
            setor=linha["setor"],
            status=linha["status"],
        )

    def cadastrar(self, equipamento):
        self._validar(equipamento)
        try:
            with self.conexao.conectar() as banco:
                cursor = banco.execute(
                    """
                    INSERT INTO equipamentos
                        (codigo_patrimonio, nome, setor, status)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        equipamento.codigo_patrimonio,
                        equipamento.nome,
                        equipamento.setor,
                        equipamento.status,
                    ),
                )
                equipamento.id = cursor.lastrowid
                return cursor.lastrowid
        except sqlite3.IntegrityError as erro:
            if "UNIQUE" in str(erro).upper():
                raise ValueError(
                    "Já existe um equipamento com esse código de patrimônio."
                ) from erro
            raise

    def listar_todos(self):
        with self.conexao.conectar() as banco:
            linhas = banco.execute(
                """
                SELECT id, codigo_patrimonio, nome, setor, status
                FROM equipamentos
                ORDER BY id DESC
                """
            ).fetchall()
        return [self._converter(linha) for linha in linhas]

    def buscar_por_codigo(self, codigo):
        with self.conexao.conectar() as banco:
            linhas = banco.execute(
                """
                SELECT id, codigo_patrimonio, nome, setor, status
                FROM equipamentos
                WHERE codigo_patrimonio LIKE ?
                ORDER BY id DESC
                """,
                (f"%{codigo.strip()}%",),
            ).fetchall()
        return [self._converter(linha) for linha in linhas]

    def atualizar(self, equipamento):
        self._validar(equipamento)
        if equipamento.id is None:
            raise ValueError("O equipamento precisa ter um ID para atualização.")
        try:
            with self.conexao.conectar() as banco:
                cursor = banco.execute(
                    """
                    UPDATE equipamentos
                    SET codigo_patrimonio = ?, nome = ?, setor = ?, status = ?
                    WHERE id = ?
                    """,
                    (
                        equipamento.codigo_patrimonio,
                        equipamento.nome,
                        equipamento.setor,
                        equipamento.status,
                        equipamento.id,
                    ),
                )
                if cursor.rowcount == 0:
                    raise ValueError("Equipamento não encontrado para atualização.")
                return cursor.rowcount
        except sqlite3.IntegrityError as erro:
            if "UNIQUE" in str(erro).upper():
                raise ValueError(
                    "Já existe outro equipamento com esse código de patrimônio."
                ) from erro
            raise

    def excluir(self, identificador):
        if identificador is None:
            raise ValueError("Informe o ID do equipamento para exclusão.")
        with self.conexao.conectar() as banco:
            cursor = banco.execute(
                "DELETE FROM equipamentos WHERE id = ?",
                (identificador,),
            )
            if cursor.rowcount == 0:
                raise ValueError("Equipamento não encontrado para exclusão.")
            return cursor.rowcount
