from banco_de_dados import database
from crud.read import buscar_medicamento_para_ajuste
from remedio import Remedio
from decimal import Decimal


def excluir_medicamento():
    medicamento = buscar_medicamento_para_ajuste(
        int(input("Digite o ID do medicamento que será excluído: ")))
    if medicamento is None:
        print("Medicamento não encontrado.")
        return
    database.remove(medicamento)
    print("Medicamento excluído com sucesso!")
