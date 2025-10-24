import crud.create
import crud.read
import crud.update
import crud.delete


def menu_principal():
    while True:
        opcao: str = input("""
============================================
    SISTEMA DE GERENCIAMENTO - PHARMACRUD 
============================================
| [1] Cadastrar Novo Medicamento           |
| [2] Listar Todos os Medicamentos         |
| [3] Buscar Medicamento por Código        |
| [4] Atualizar Medicamento no Sistema     |
| [5] Excluir Medicamento do Sistema       |
| [0] Sair                                 |
============================================
Digite a opção desejada: """)
        try:
            match opcao:
                case "1":
                    menu_cadastro()
                case "2":
                    menu_listagem()
                case "3":
                    menu_busca()
                case "4":
                    menu_atualizacao()
                case "5":
                    menu_exclusao()
                case "0":
                    print("Saindo do sistema...")
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro ao processar a opção: {e}")


def menu_cadastro():
    while True:
        opcao: str = input("""
============================================
        CADASTRO DE NOVO MEDICAMENTO
============================================
| [1] Iniciar Cadastro                     |
| [0] Voltar ao Menu Principal             |
============================================          
Digite a opção desejada: """)

        try:
            match opcao:
                case "1":
                    crud.create.obter_dados_do_usuario_e_cadastrar_remedio()
                    print("\nMedicamento cadastrado com sucesso!\n")
                case "0":
                    print("Voltando ao menu principal...")
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro ao processar a opção: {e}")


def menu_listagem():
    while True:
        opcao: str = input("""
============================================
        VISUALIZAR TODOS OS MEDICAMENTOS
============================================
| [1] Visualizar Medicamentos              |
| [0] Voltar ao Menu Principal             |
============================================
Digite a opção desejada: """)

        try:
            match opcao:
                case "1":
                    crud.read.listar_medicamentos()
                case "0":
                    print("Voltando ao menu principal...")
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro ao processar a opção: {e}")


def menu_busca():
    while True:
        opcao: str = input("""
============================================
        BUSCA DE MEDICAMENTO POR CÓDIGO
============================================
| [1] Buscar Medicamento                   |
| [0] Voltar ao Menu Principal             |
============================================
Digite a opção desejada: """)
        try:
            match opcao:
                case "1":
                    crud.read.buscar_medicamento_por_id(
                        int(input("Digite o ID do medicamento: ")))
                case "0":
                    print("Voltando ao menu principal...")
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro ao processar a opção: {e}")


def menu_atualizacao():

    medicamento = crud.read.buscar_medicamento_para_ajuste(
        int(input("Digite o ID do medicamento a ser atualizado: ")))
    if medicamento is None:
        print("Medicamento não encontrado.")
        return

    while True:
        opcao: str = input("""
============================================
ATUALIZAÇÃO DE INFORMAÇÕES DO MEDICAMENTO
============================================
| [1] Atualizar Nome                       |
| [2] Atualizar Princípio Ativo            |
| [3] Atualizar Apresentação               |
| [4] Atualizar Concentração               |
| [5] Atualizar Fabricante                 |
| [6] Atualizar Preço                      |
| [7] Atualizar Quantidade em Estoque      |
| [8] Atualizar Receita Obrigatória        |
| [9] Atualizar Data de Validade           |
| [10] Disponibilidade na Farmácia Popular |                                                      
| [0] Voltar ao Menu Principal             |
============================================
Digite a opção desejada: """)
        try:
            match opcao:
                case "0":
                    print("Voltando ao menu principal...")
                    break
                case "1":
                    crud.update.alterar_nome(medicamento)
                case "2":
                    crud.update.alterar_principio_ativo(medicamento)
                case "3":
                    crud.update.alterar_apresentacao(medicamento)
                case "4":
                    crud.update.alterar_concentracao(medicamento)
                case "5":
                    crud.update.alterar_fabricante(medicamento)
                case "6":
                    crud.update.alterar_preco(medicamento)
                case "7":
                    crud.update.alterar_quantidade_estoque(medicamento)
                case "8":
                    crud.update.alterar_receita_obrigatoria(medicamento)
                case "9":
                    crud.update.alterar_data_validade(medicamento)
                case "10":
                    crud.update.alterar_disponibilidade_farmacia_popular(
                        medicamento)
                case _:
                    print("Opção inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro ao processar a opção: {e}")


def menu_exclusao():
    while True:
        opcao: str = input("""
============================================
    EXCLUSÃO DE MEDICAMENTO DO SISTEMA
============================================
| [1] Excluir Medicamento                  |
| [0] Voltar ao Menu Principal             |
============================================
Digite a opção desejada: """)
        try:
            match opcao:
                case "1":
                    crud.delete.excluir_medicamento()
                case "0":
                    print("Voltando ao menu principal...")
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
        except Exception as e:
            print(f"Erro ao processar a opção: {e}")
