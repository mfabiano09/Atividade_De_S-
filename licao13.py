def segundo_maior():
    # Lista com 6 números
    numeros = [12, 7, 25, 18, 3, 10]

    # Encontra o maior número
    maior = max(numeros)

    # Cria uma nova lista excluindo o maior
    restantes = [n for n in numeros if n != maior]

    # Encontra o segundo maior
    segundo_maior = max(restantes)

    # Exibe o resultado
    print("Lista original:", numeros)
    print("Segundo maior número:", segundo_maior)

# Executa a função
segundo_maior()
