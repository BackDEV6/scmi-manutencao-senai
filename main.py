from tkinter import messagebox

from interface.app import AppManutencao
from database.conexao import ConexaoDB
from dao.equipamento_dao import EquipamentoDAO
from models.equipamento import Equipamento


def main():
    try:
        conexao = ConexaoDB()
        dao = EquipamentoDAO(conexao)

        app = AppManutencao(
            dao=dao,
            equipamento_factory=Equipamento,
        )
        app.mainloop()
    except Exception as erro:
        # Erros ocorridos antes da abertura da janela principal.
        try:
            messagebox.showerror(
                "Erro ao iniciar o SCMI",
                f"Não foi possível iniciar o sistema.\\n\\n{erro}",
            )
        except Exception:
            print(f"Erro ao iniciar o SCMI: {erro}")
        raise


if __name__ == "__main__":
    main()
