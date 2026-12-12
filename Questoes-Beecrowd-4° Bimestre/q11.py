idades_cadastradas = []


while True:
    idade = int(input())

    if idade < 0:
        break

    idades_cadastradas.append(idade)

media = sum(idades_cadastradas) / len(idades_cadastradas)

print(f"{media:.2f}")