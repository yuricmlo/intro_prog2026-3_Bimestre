N = int(input())

testes = []

for i in range(N):
    v1, v2, v3 = map(float, input().split())
    testes.append((v1, v2, v3))

for v1, v2, v3 in testes:
    media_do_teste_atual = (v1 * 2 + v2 * 3 + v3 * 5) / 10
    print(f"{media_do_teste_atual:.1f}")

