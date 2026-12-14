n = int(input())

for _ in range(n):
    linha = input()
    palavras = linha.split()
    mensagem = "".join(palavra[0] for palavra in palavras)
    print(mensagem)