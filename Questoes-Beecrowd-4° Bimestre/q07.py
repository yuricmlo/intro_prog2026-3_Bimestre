while True:
    m, n = map(int, input().split())

    if m <= 0 or n <= 0:
        break

    inicio = min(m, n) # Inicia a partir do menor número entre m e n
    fim = max(m, n) # Finaliza no maior número entre m e n

    c = 0
    valores = []

    for i in range(inicio, fim + 1):
        valores.append(i)
        c += i

    print(*valores, f"Sum={c}")


