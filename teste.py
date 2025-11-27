numeros = [1, 2, 4, 5, 7, 8, 12, 20, 37, 40]
posicao = 2
filtrados = [n for n in numeros if ((n >> posicao) & 1) == 1]

print(filtrados)
