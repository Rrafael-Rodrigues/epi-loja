from cadastros import cadastrar_produto, cadastrar_cliente, cadastrar_vendedor
from vendas import realizar_venda, ver_estoque
from financeiro import relatorio_vendas


def menu():
    while True:
        print("\n=== EPI LOJA ===")
        print("1 - Cadastrar produto")
        print("2 - Cadastrar cliente")
        print("3 - Cadastrar vendedor")
        print("4 - Realizar venda")
        print("5 - Ver estoque")
        print("6 - Relatório de vendas")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            cadastrar_cliente()
        elif opcao == "3":
            cadastrar_vendedor()
        elif opcao == "4":
            realizar_venda()
        elif opcao == "5":
            ver_estoque()
        elif opcao == "6":
            relatorio_vendas()
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()

