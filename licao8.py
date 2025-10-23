import random

def ordenar_numeros():
    # Criar uma lista com 10 números aleatórios entre 1 e 100
    numeros = [random.randint(1, 100) for _ in range(10)]
    
    print("Lista original:", numeros)
    
    # Ordenar em ordem crescente
    crescente = sorted(numeros)
    print("Ordem crescente:", crescente)
    
    # Ordenar em ordem decrescente
    decrescente = sorted(numeros, reverse=True)
    print("Ordem decrescente:", decrescente)

# Executar a função
ordenar_numeros()
