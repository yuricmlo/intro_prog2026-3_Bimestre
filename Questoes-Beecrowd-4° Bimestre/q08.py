a = 0
g = 0
d = 0


while True:
    codigo = int(input())


    if codigo == 1:
        a += 1

    elif codigo == 2:
       g += 1

    elif codigo == 3:
       d += 1

    elif codigo == 4:
        break

print("MUITO OBRIGADO")

print(f"Alcool: {a}")
print(f"Gasolina: {g}")
print(f"Disel: {d}")