# Crie uma lista de números de 1 a 10 e mostre apenas os números pares.
numeros_pares = list(range(1,11))
for i in numeros_pares :
    if i% 2== 0:
        print(i)