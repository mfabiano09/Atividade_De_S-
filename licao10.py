def analisar_frase():
    # Solicita uma frase ao usuário
    frase = input("Digite uma frase: ")

    # Transforma a frase em uma lista de palavras
    palavras = frase.split()

    # Mostra a quantidade de palavras
    print(f"\nQuantidade de palavras: {len(palavras)}")

    # Mostra a primeira e a última palavra
    if palavras:
        print(f"Primeira palavra: {palavras[0]}")
        print(f"Última palavra: {palavras[-1]}")
    else:
        print("Nenhuma palavra foi digitada.")

# Executa a função
analisar_frase()
