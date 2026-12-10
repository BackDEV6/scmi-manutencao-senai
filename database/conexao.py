import sqlite3
from contextlib import contextmanager
from pathlib import Path


class ConexaoDB:
    """Gerencia conexões SQLite e cria a estrutura inicial do SCMI."""

    def __init__(self, caminho=None):
        raiz_projeto = Path(__file__).resolve().parent.parent
        self.caminho = Path(caminho) if caminho else raiz_projeto / "database" / "scmi.db"
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        self.criar_tabelas()

    @contextmanager
    def conectar(self):
        """Abre uma conexão e garante seu fechamento ao final da operação."""
        conexao = sqlite3.connect(self.caminho)
        conexao.row_factory = sqlite3.Row
        try:
            conexao.execute("PRAGMA foreign_keys = ON")
            yield conexao
            conexao.commit()
        except Exception:
            conexao.rollback()
            raise
        finally:
            conexao.close()

    def criar_tabelas(self):
        with self.conectar() as conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS equipamentos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    codigo_patrimonio TEXT NOT NULL UNIQUE,
                    nome TEXT NOT NULL,
                    setor TEXT NOT NULL,
                    status TEXT NOT NULL
                        CHECK (status IN (
                            'Operacional',
                            'Em Manutenção',
                            'Inativo'
                        ))
                )
            """)
