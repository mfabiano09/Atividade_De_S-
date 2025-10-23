def verificar_nome():
    # Lista com 5 nomes
    nomes = ["Ana", "Bruno", "Carlos", "Caio", "Eduardo"]
    
    # Solicita um nome ao usuário
    nome_usuario = input("Digite um nome para verificar: ")
    
    # Verifica se o nome está na lista
    if nome_usuario in nomes:
        print(f"{nome_usuario} está na lista!")
    else:
        print(f"{nome_usuario} não foi encontrado na lista.")

# Executa a função
verificar_nome()
