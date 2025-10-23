def ordenar_nomes():
    # Solicita 5 nomes ao usuário
    nomes = []
    for i in range(1, 6):
        nome = input(f"Digite o nome {i}: ")
        nomes.append(nome)

    # Cria uma nova lista com os nomes em ordem alfabética inversa
    nomes_inverso = sorted(nomes, reverse=True)

    # Exibe as duas listas
    print("\nLista original:", nomes)
    print("Lista em ordem alfabética inversa:", nomes_inverso)

# Executa a função
ordenar_nomes()
