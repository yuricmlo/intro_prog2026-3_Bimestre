n = int(input())

tent_saque = 0
tent_bloq = 0
tent_ataque = 0

sucesso_saque = 0
sucesso_bloq = 0
sucesso_ataque = 0

for _ in range(n):
    nome = input()
    s, b, a = map(int, input().split())
    s1, b1, a1 = map(int, input().split())

    tent_saque += s
    tent_bloq += b
    tent_ataque += a

    sucesso_saque += s1
    sucesso_bloq += b1
    sucesso_ataque += a1

pct_saque = (sucesso_saque / tent_saque) * 100
pct_bloq = (sucesso_bloq / tent_bloq) * 100
pct_ataque = (sucesso_ataque / tent_ataque) * 100

print(f"Pontos de Saque: {pct_saque:.2f} %.")
print(f"Pontos de Bloqueio: {pct_bloq:.2f} %.")
print(f"Pontos de Ataque: {pct_ataque:.2f} %.")