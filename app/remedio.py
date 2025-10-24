from decimal import Decimal


class Remedio:

    _id_counter = 0

    def __init__(self, nome: str, principio_ativo: str, apresentacao: str,
                 concentracao: str, fabricante: str, preco: Decimal,
                 quantidade_estoque: int, receita_obrigatoria: bool,
                 data_validade: str, disponivel_farmacia_popular: bool):

        Remedio._id_counter += 1
        self.id = Remedio._id_counter
        self.nome = nome
        self.principio_ativo = principio_ativo
        self.apresentacao = apresentacao
        self.concentracao = concentracao
        self.fabricante = fabricante
        self.preco = preco
        self.quantidade_estoque = quantidade_estoque
        self.receita_obrigatoria = receita_obrigatoria
        self.data_validade = data_validade
        self.disponivel_farmacia_popular = disponivel_farmacia_popular

    def __repr__(self) -> str:
        return (f"Remedio(id={self.id}, nome={self.nome}, principio_ativo={self.principio_ativo}, "
                f"apresentacao={self.apresentacao}, concentracao={self.concentracao}, "
                f"fabricante={self.fabricante}, preco={self.preco}, "
                f"quantidade_estoque={self.quantidade_estoque}, "
                f"receita_obrigatoria={self.receita_obrigatoria}, "
                f"data_validade={self.data_validade}, "
                f"disponivel_farmacia_popular={self.disponivel_farmacia_popular})")

    def __str__(self) -> str:
        receita = "Sim" if self.receita_obrigatoria else "Não"
        farmacia_popular = "Sim" if self.disponivel_farmacia_popular else "Não"

        return (f"""
------------------------------------
{self.nome} ({self.principio_ativo})
------------------------------------
Apresentação: {self.apresentacao}
Concentração: {self.concentracao}
Fabricante: {self.fabricante}
Validade: {self.data_validade}
Preço: R${self.preco:.2f}
Estoque: {self.quantidade_estoque}
Receita Obrigatória: {receita}
Farmácia Popular: {farmacia_popular}
------------------------------------\n
""")

    def atualizar_preco(self, novo_preco: Decimal):
        if novo_preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        self.preco = novo_preco

    def atualizar_quantidade_estoque(self, nova_quantidade: int):
        if nova_quantidade < 0:
            raise ValueError("A quantidade em estoque não pode ser negativa.")
        self.quantidade_estoque = nova_quantidade
