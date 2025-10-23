def exibir_produtos():

    produtos = ["Arroz", "Feijão", "Macarrão", "Óleo", "Açúcar"]

    precos = [5.99, 4.50, 3.75, 6.20, 2.80]

    for nome, preco in zip(produtos, precos):
        print(f"Produto: {nome} - Preço: R${preco:.2f}")

exibir_produtos()
