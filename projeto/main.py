from database import *

criar_tabela()

def menu():
    while True:
        print("\n===== CADASTRO DE PRODUTOS =====")
        print("1 - Adicionar produto")
        print("2 - Listar produtos")
        print("3 - Atualizar produto")
        print("4 - Deletar produto")
        print("5 - Sair")

        opc = input("Escolha uma opção: ")

        if opc == "1":
            nome = input("Nome do produto: ")
            preco = float(input("Preço: "))
            adicionar_produtosmake(nome, preco)

        elif opc == "2":
            produtos = listar_produtosmake()
            print("\n--- Lista de produtos ---")
            for p in produtos:
                print(f"ID: {p[0]} | Nome: {p[1]} | Preço: R${p[2]}")

        elif opc == "3":
            id = int(input("ID do produto: "))
            nome = input("Novo nome: ")
            preco = float(input("Novo preço: "))
            atualizar_produtosmake(id, nome, preco)

        elif opc == "4":
            id = int(input("ID do produto: "))
            deletar_produtomakes(id)

        elif opc == "5":
            break

        else:
            print("Opção inválida!")

menu()
