# Crie uma lista de números de 1 a 10 e mostre apenas os números pares.
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeros_pares = []

for numero in numeros:
  if numero % 2 == 0:  #Verifica se o resto da divisão por 2 é 0
    numeros_pares.append(numero)

print(numeros_pares)

