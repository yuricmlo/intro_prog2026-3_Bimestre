h_ini , h_fin = map(int, input().split())

if h_fin > h_ini:
    dur = h_fin - h_ini
    print(f"O JOGO DUROU {dur} HORAS(S)")

elif h_fin <= h_ini:
    dur2 = (24 - h_ini) + h_fin
    print(f"O JOGO DUROU {dur2} HORAS(S)")