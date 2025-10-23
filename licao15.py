def lista_de_compras():
    compras = []

    while True:
        print("\nMenu:")
        print("1 - Adicionar item")
        print("2 - Remover item")
        print("3 - Mostrar lista")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            item = input("Digite o nome do item para adicionar: ")
            compras.append(item)
            print(f"'{item}' foi adicionado à lista.")

        elif opcao == "2":
            item = input("Digite o nome do item para remover: ")
            if item in compras:
                compras.remove(item)
                print(f"'{item}' foi removido da lista.")
            else:
                print(f"'{item}' não está na lista.")

        elif opcao == "3":
            if compras:
                print("\nLista de compras:")
                for i, item in enumerate(compras, start=1):
                    print(f"{i}. {item}")
            else:
                print("A lista de compras está vazia.")

        elif opcao == "4":
            print("Encerrando o programa. Até mais!")
            break

        else:
            print("Opção inválida. Tente novamente.")

# Executa o programa
lista_de_compras()
