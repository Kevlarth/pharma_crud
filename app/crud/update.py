from banco_de_dados import database
from crud.read import buscar_medicamento_para_ajuste
from remedio import Remedio
from decimal import Decimal


def alterar_nome(medicamento: Remedio):
    novo_nome: str = input("Digite o novo nome do medicamento: ")
    medicamento.nome = novo_nome
    print("Nome atualizado com sucesso!")


def alterar_principio_ativo(medicamento: Remedio):
    novo_principio_ativo: str = input(
        "Digite o novo princípio ativo do medicamento: ")
    medicamento.principio_ativo = novo_principio_ativo
    print("Princípio ativo atualizado com sucesso!")


def alterar_apresentacao(medicamento: Remedio):
    nova_apresentacao = input("Digite a nova apresentação do medicamento: ")
    medicamento.apresentacao = nova_apresentacao
    print("Apresentação atualizada com sucesso!")


def alterar_concentracao(medicamento: Remedio):
    nova_concentracao = input("Digite a nova concentração do medicamento: ")
    medicamento.concentracao = nova_concentracao
    print("Concentração atualizada com sucesso!")


def alterar_fabricante(medicamento: Remedio):
    novo_fabricante = input("Digite o novo fabricante do medicamento: ")
    medicamento.fabricante = novo_fabricante
    print("Fabricante atualizado com sucesso!")


def alterar_preco(medicamento: Remedio):
    try:
        novo_preco = Decimal(
            input("Digite o novo preço do medicamento (R$): "))
        medicamento.atualizar_preco(novo_preco)
        print("Preço atualizado com sucesso!")
    except ValueError as e:
        print(f"Erro ao atualizar o preço: {e}")


def alterar_quantidade_estoque(medicamento: Remedio):
    try:
        nova_quantidade = int(input("Digite a nova quantidade em estoque: "))
        medicamento.atualizar_quantidade_estoque(nova_quantidade)
        print("Quantidade em estoque atualizada com sucesso!")
    except ValueError as e:
        print(f"Erro ao atualizar a quantidade em estoque: {e}")


def alterar_receita_obrigatoria(medicamento: Remedio):
    resposta = input(
        "O medicamento exige receita obrigatória? (s/n): ").strip().lower()
    if resposta in ['s', 'n']:
        medicamento.receita_obrigatoria = (resposta == 's')
        print("Informação de receita obrigatória atualizada com sucesso!")
    else:
        print("Entrada inválida. Por favor, digite 's' para sim ou 'n' para não.")


def alterar_data_validade(medicamento: Remedio):
    nova_data_validade = input("Digite a nova data de validade (DD/MM/AAAA): ")
    medicamento.data_validade = nova_data_validade
    print("Data de validade atualizada com sucesso!")


def alterar_disponibilidade_farmacia_popular(medicamento: Remedio):
    resposta = input(
        "O medicamento está disponível na Farmácia Popular? (s/n): ").strip().lower()
    if resposta in ['s', 'n']:
        medicamento.disponivel_farmacia_popular = (resposta == 's')
        print("Disponibilidade na Farmácia Popular atualizada com sucesso!")
    else:
        print("Entrada inválida. Por favor, digite 's' para sim ou 'n' para não.")
