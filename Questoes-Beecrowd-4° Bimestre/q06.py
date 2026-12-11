# Cobaias: Sapos, ratos, coelhos
# Percentual: total do (tipo/total geral) * 100

N = int(input())

quant_todos_os_casos = []

Coelhos = []
Ratos = []
Sapos = []

for i in range(N):
    Quantia, Tipo = input().split()
    Quantia = int(Quantia)

    if Quantia < 1 or Quantia > 15:
            break

    if Tipo == "C":
          Coelhos.append(Quantia)

    elif Tipo == "R":
          Ratos.append(Quantia)

    elif Tipo == "S":
          Sapos.append(Quantia)
        

    quant_todos_os_casos.append(Quantia)

quantia_total = sum(quant_todos_os_casos)
quantia_coelhos = sum(Coelhos)
quantia_ratos = sum(Ratos)
quantia_sapos = sum(Sapos)
percentual_coelhos = (quantia_coelhos / quantia_total) * 100
percentual_ratos = (quantia_ratos / quantia_total) * 100
percentual_sapos = (quantia_sapos / quantia_total) * 100


print(f"Total: {quantia_total} cobaias")
print(f"Total de coelhos: {quantia_coelhos}")
print(f"Total de ratos: {quantia_ratos}")
print(f"Total de sapos: {quantia_sapos}")
print(f"Percentual de coelhos: {percentual_coelhos:.2f} %")
print(f"Percentual de ratos: {percentual_ratos:.2f} %")
print(f"Percentual de sapos: {percentual_sapos:.2f} %")
