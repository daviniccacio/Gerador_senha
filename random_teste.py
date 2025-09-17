# Entendendo como funciona a biblioteca Random

import random
# Random - Número entre 0 e 1
numero_aleatorio = random.random()
print(f"{numero_aleatorio:.0f}" )

# Randrange (exclusivo) e Randint (inclusivo)
# Randrange:
numero_aleatorio2 = random.randrange(0, 100)
print(numero_aleatorio2)
# Randint:
numero_aleatorio3 = random.randint(0, 100)
print(numero_aleatorio3)

# Randrange aceita um terceiro argumento, a função 'step' que determina um incremento
numero_aleatorio4 = random.randrange(0, 100, 5)
print(numero_aleatorio4)

# Choice e Choices (pode pegar itens repetidos)
# Choice:
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
print(random.choice(numeros))
# Choices (o parametro k define quantos números irá pegar):
print(random.choices(numeros, k=2))

# Sample (sempre irá pegar números aleatorios sem repetir um número)
print(random.sample(numeros, k=3))

# Shuffle (recebe uma lista e poderá embaralhar aleatoriamente a ordem dos elementos da lista oroginal)
print("Lista original: ")
print(numeros)
# Shuffle:
random.shuffle(numeros)
print("Lista embaralhada: ")
print(numeros)