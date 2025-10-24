from banco_de_dados import database
from remedio import Remedio
from decimal import Decimal


def obter_dados_do_usuario_e_cadastrar_remedio() -> None:

    def obter_dados():
        nome: str = input("Nome do remédio: ")
        principio_ativo: str = input("Princípio ativo: ")
        apresentacao: str = input("Apresentação: ")
        concentracao: str = input("Concentração: ")
        fabricante: str = input("Fabricante: ")
        preco: Decimal = Decimal(input("Preço (R$): "))
        quantidade_estoque: int = int(input("Quantidade em estoque: "))
        receita_obrigatoria: bool = input(
            "Receita obrigatória (s/n): ").strip().lower() == 'n'
        data_validade: str = input("Data de validade (DD/MM/AAAA): ")
        disponivel_farmacia_popular: bool = input(
            "Disponível na Farmácia Popular (s/n): ").strip().lower() == 'n'

        return (nome, principio_ativo, apresentacao, concentracao, fabricante,
                preco, quantidade_estoque, receita_obrigatoria, data_validade,
                disponivel_farmacia_popular)

    def cadastrar_item(nome: str, principio_ativo: str, apresentacao: str,
                       concentracao: str, fabricante: str, preco: Decimal,
                       quantidade_estoque: int, receita_obrigatoria: bool,
                       data_validade: str, disponivel_farmacia_popular: bool) -> None:

        database.append(Remedio(
            nome=nome,
            principio_ativo=principio_ativo,
            apresentacao=apresentacao,
            concentracao=concentracao,
            fabricante=fabricante,
            preco=preco,
            quantidade_estoque=quantidade_estoque,
            receita_obrigatoria=receita_obrigatoria,
            data_validade=data_validade,
            disponivel_farmacia_popular=disponivel_farmacia_popular
        ))

    cadastrar_item(*obter_dados())
