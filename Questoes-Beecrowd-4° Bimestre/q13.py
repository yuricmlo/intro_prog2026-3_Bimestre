n = int(input())

for _ in range(n):
    s1, s2 = input().split()
    resultado = []

    tam_min = min(len(s1), len(s2))

    for i in range(tam_min):
        resultado.append(s1[i])
        resultado.append(s2[i])

    resultado.append(s1[tam_min:])
    resultado.append(s2[tam_min:])

    print("".join(resultado))