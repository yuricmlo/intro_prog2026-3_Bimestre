# Jogo da Velha em Python


def mostrar_tabuleiro(tab):
        for linha in tab:
            print("  |  ".join(linha))


def verificar_vitoria(tab, jogador):
      
      # Verifica as linhas

      for i in range(3):
        if tab[i][0] == jogador and  tab[i][1] == jogador and tab[i][2] == jogador:
              return True

    # Verifica as colunas
        
      for i in range(3):
        if tab[0][i] == jogador and  tab[1][i] == jogador and tab[2][i] == jogador:
                return True
        

      if tab[0][0] == jogador and tab[1][1] == jogador and tab[2][2] == jogador:
     
        return True

      if tab[0][2] == jogador and tab[1][1] == jogador and tab[2][0] == jogador:

        return True


      return False

        
tabuleiro = [ ["1", "2", "3"],
              ["4", "5", "6"],
              ["7", "8", "9"]]

jogador_atual = "X"

for rodada in range(9): # Pega a função de cima para mostrar o tabuleiro
      

# Mostra o tabuleiro e pergunta num input qual posição o jogador quer marcar
#Transforma o número que ele digitou na contagem da lista (que começa em 0)
#Econtra no tabuleiro a linha e coluna correspondentes a escolha do jogador
      mostrar_tabuleiro(tabuleiro)
      escolha = input(f"Jogador {jogador_atual}, escolha uma posição (1-9):")
      pos = int(escolha) - 1
      linha, coluna = pos // 3, pos % 3

# Verifica se a posição que o jogador escolheu já está ocupada
      if tabuleiro[linha][coluna] in ["X", "O"]:
            print("Posição já ocupada. Tente outra.")
            continue

# Se não estiver ocupada, marca essa posição com o símbolo.
# Se estiver ocupada, avisa ao jogador e o continue volta 
# para o início do for 
      tabuleiro[linha][coluna] = jogador_atual

# Pega a função anterior e se retornar True, parabeniza
# o jogador e encerra o laço com break 
      if verificar_vitoria(tabuleiro, jogador_atual):
           mostrar_tabuleiro(tabuleiro)
           print(f"Jogador {jogador_atual} venceu. Parabéns!")
           break
        

# Se ninguém venceu ainda e o laço não parou,
# quem era "O" vira "X" e quem era "X" vira "O"
      if jogador_atual == "O":
            jogador_atual = "X"

      else:
            jogador_atual = "O"

