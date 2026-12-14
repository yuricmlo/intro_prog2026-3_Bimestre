n = int(input())
x = [int(num) for num in input().split()]

menor_valor = x[0]
posicao = 0

for i, valor in enumerate(x):
    if valor < menor_valor:
        menor_valor = valor
        posicao = i

print(f"Menor valor: {menor_valor}")
print(f"Posicao: {posicao}")