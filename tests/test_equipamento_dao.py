import tempfile
import unittest
from pathlib import Path

from database.conexao import ConexaoDB
from dao.equipamento_dao import EquipamentoDAO
from models.equipamento import Equipamento


class TestEquipamentoDAO(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        banco = Path(self.temp_dir.name) / "teste.db"
        self.dao = EquipamentoDAO(ConexaoDB(banco))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_cadastrar_listar_atualizar_excluir(self):
        equipamento = Equipamento(
            codigo_patrimonio="MAQ-001",
            nome="Torno CNC",
            setor="Usinagem",
            status="Operacional",
        )
        novo_id = self.dao.cadastrar(equipamento)
        self.assertIsNotNone(novo_id)

        registros = self.dao.listar_todos()
        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0].codigo_patrimonio, "MAQ-001")

        registros[0].nome = "Torno CNC Atualizado"
        registros[0].status = "Em Manutenção"
        self.dao.atualizar(registros[0])

        atualizado = self.dao.listar_todos()[0]
        self.assertEqual(atualizado.nome, "Torno CNC Atualizado")
        self.assertEqual(atualizado.status, "Em Manutenção")

        self.dao.excluir(novo_id)
        self.assertEqual(self.dao.listar_todos(), [])

    def test_nao_permite_codigo_duplicado(self):
        primeiro = Equipamento("MAQ-002", "Prensa", "Metalurgia", "Operacional")
        segundo = Equipamento("MAQ-002", "Outra prensa", "Metalurgia", "Inativo")
        self.dao.cadastrar(primeiro)
        with self.assertRaises(ValueError):
            self.dao.cadastrar(segundo)

    def test_buscar_por_codigo(self):
        self.dao.cadastrar(
            Equipamento("MAQ-ABC", "Furadeira", "Montagem", "Operacional")
        )
        resultado = self.dao.buscar_por_codigo("ABC")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].nome, "Furadeira")


if __name__ == "__main__":
    unittest.main()
