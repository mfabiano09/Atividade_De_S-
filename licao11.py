def filtrar_numeros():
    numeros = []

    # Solicita 10 números ao usuário
    for i in range(1, 11):
        num = int(input(f"Digite o número {i}: "))
        numeros.append(num)

    # Cria uma nova lista com números maiores que 10
    maiores_que_10 = [n for n in numeros if n > 10]

    # Exibe as duas listas
    print("\nLista completa:", numeros)
    print("Números maiores que 10:", maiores_que_10)

# Executa a função
filtrar_numeros()
