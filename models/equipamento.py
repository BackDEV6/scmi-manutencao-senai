from dataclasses import dataclass
from typing import Optional


@dataclass
class Equipamento:
    """Representa um equipamento cadastrado no SCMI."""

    codigo_patrimonio: str
    nome: str
    setor: str
    status: str
    id: Optional[int] = None

    def __post_init__(self):
        self.codigo_patrimonio = self.codigo_patrimonio.strip()
        self.nome = self.nome.strip()
        self.setor = self.setor.strip()
        self.status = self.status.strip()

        if not all((self.codigo_patrimonio, self.nome, self.setor, self.status)):
            raise ValueError("Todos os campos do equipamento são obrigatórios.")
