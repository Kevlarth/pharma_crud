from banco_de_dados import database


def listar_medicamentos():
    if not database:
        print("Nenhum medicamento cadastrado.")
        return

    print("""\n============================================
        LISTAGEM DE TODOS OS MEDICAMENTOS
============================================""")
    for remedio in database:
        print(f"ID: {remedio.id} | Nome: {remedio.nome}")
    print("============================================")


def buscar_medicamento_para_ajuste(remedio_id: int):
    for remedio in database:
        if remedio.id == remedio_id:
            return remedio
    return None


def buscar_medicamento_por_id(remedio_id: int):
    for remedio in database:
        if remedio.id == remedio_id:
            return print(f"\n{remedio}")
    return None
