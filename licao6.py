def analisar_notas():
    notas = []

    for i in range(1, 6):
        nota = float(input(f"Digite a nota {i}: "))
        notas.append(nota)

    media = sum(notas) / len(notas)

    acima_da_media = sum(1 for nota in notas if nota > media)

    print(f"\nMédia das notas: {media:.2f}")
    print(f"Quantidade de notas acima da média: {acima_da_media}")

analisar_notas()
