n1 = float(input())
n2 = float(input())
n3 = float(input())
n4 = float(input())
n5 = float(input())
n6 = float(input())

numeros = []
numeros_positivos = []

numeros.extend([n1, n2, n3, n4, n5, n6])


quant_posit = 0

for numero in numeros:
    if numero > 0:
        quant_posit += 1
        numeros_positivos.append(numero)

media = sum(numeros_positivos) / len(numeros_positivos)

print(f"{quant_posit} valores positivos")
print(f"{media:.1f}")




