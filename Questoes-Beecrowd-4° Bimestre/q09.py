# Quem tiver uma quantidade maior de votórias em cada jogo (Grenal), é o vencedor

total_grenais = 0
total_gremio = 0
total_inter = 0
empates = 0

while True:
    inter, gremio = map(int, input().split())

    total_grenais += 1

    if inter > gremio:
        total_inter += 1
    elif gremio > inter:
        total_gremio += 1
    else:
        empates += 1

    print("Novo grenal (1-sim 2-nao)")

    resp = int(input())

    if resp != 2:
        break

print(f"{total_grenais} grenais")
print(f"Inter:{total_inter}")
print(f"Gremio:{total_gremio}")
print(f"Empates:{empates}")

if total_inter > total_gremio:
    print("Inter venceu mais")

elif total_gremio > total_inter:
    print(f"Gremio venceu mais")

else:
    print("Nao houve vencedor")
