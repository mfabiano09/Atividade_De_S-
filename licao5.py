lista_numerica = list(range(1, 11))

pares = [n for n in lista_numerica if n % 2 == 0]
print("Números pares:", pares)

impares = [n for n in lista_numerica if n % 2 !=0]
print("Números impares:", impares)