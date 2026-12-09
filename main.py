"""
Ponto de entrada do SCMI.
Aguarda a implementação do Back-end pelo Integrante A.

Após receber o DAO e o modelo, ajuste os imports e a criação das instâncias
na função main(), conforme as instruções de INTEGRACAO_BACKEND.md.
"""
from interface.app import AppManutencao


def main():
    # INTEGRAÇÃO PENDENTE:
    # from database.conexao import ConexaoDB
    # from dao.equipamento_dao import EquipamentoDAO
    # from models.equipamento import Equipamento
    #
    # conexao = ConexaoDB(...)
    # dao = EquipamentoDAO(conexao)
    # app = AppManutencao(dao=dao, equipamento_factory=Equipamento)
    #
    # Enquanto o Back-end não estiver pronto, a interface pode ser
    # visualizada com o modo demonstrativo:
    app = AppManutencao(dao=None)
    app.mainloop()


if __name__ == "__main__":
    main()
