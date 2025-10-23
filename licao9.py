def remover_repeticoes():
    # Lista com 8 números inteiros (alguns repetidos)
    numeros = [4, 7, 2, 4, 9, 2, 5, 7]
    
    # Remover repetições usando set() e converter de volta para lista
    sem_repeticao = list(set(numeros))
    
    # Exibir resultado
    print("Lista original:", numeros)
    print("Lista sem repetições:", sem_repeticao)

# Executar a função
remover_repeticoes()
