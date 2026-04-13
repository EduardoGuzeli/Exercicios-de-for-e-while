"""for numero in range (0, 51):
    print(numero)"""

"""for numero in range (200,99,-1):
    print(numero)"""

"""for numero in range(1,100, 2):
    print(numero)"""

"""import random
sorteio = []
for _ in range(20):
    # random.randint(a, b) sorteia um inteiro N, tal que a <= N <= b
    numero = random.randint(1, 50)
    sorteio.append(numero)
print("Números sorteados:", sorteio)"""

"""a = int(input("Digite um número: "))
b = int(input("Digite outro número: "))


if b < a:
    c = a
    a = b
    b = c

if a%2 == 0:
    a += 1

for numero in range (a,b+1,2):
    print(numero)"""

"""
total = 1
numero = 1
n = int(input("Digite um número inteiro: "))

while n < 0:
    n = int(input("Digite um número inteiro valido: "))

if n < 2:
    print(f"O fatorial de {n}! = 1")
else:
    for numero in range(n, 1, -1):
        total = total * numero

if numero > 1:
    print(f"O fatorial de {n}! = {total}")"""


""" Solicite a quantidade de alunos de uma turma e a quantidade de notas.
 Para cada aluno, solicite as
suas notas e exiba a sua respectiva média."""
"""
alunos = 0

while alunos <=0:
    alunos = int(input("Digite a quantidades de alunos: "))

for numero in range (alunos):
    nome = input("Digie o nome do aluno: ")
    print(f"Aluno {nome}:\n")
    Cp1 = float(input("Digite a CP1: "))
    while Cp1 < 0 or Cp1 > 10:
        print("Nota invalida!")
        Cp1 = float(input("Digite a nota do CP1:"))

    Cp2 = float(input("Digite a CP2: "))
    while Cp2 < 0 or Cp2 > 10:
        print("Nota invalida!")
        Cp2 = float(input("Digite a nota do CP2:"))

    media = (Cp1 + Cp2) / 2
    print(f"Aluno {nome} Media: {media}")"""


"""for numero in range(2,1000):
    primo = True

    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print(numero)
"""
"""n = 0
while n < 2:
    n = int(input("Digite um número inteiro (maior que 1): "))

print(f"Os números primos até {n} são:\n")

for numero in range(2, n + 1):
    primo = True

    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print(numero)"""

import random

aleatorio = random.randint(1,100)
tentativa = 1
chute = 0
while True:
    print(f"{tentativa}-Tentativa")
    chute = int(input("Digite um numero de (1 a 100): "))
    if chute != aleatorio:
        tentativa += 1

        if chute > aleatorio:
            print(f"O número secreto é menor que {chute}")
        elif chute < aleatorio:
            print(f"O número secreto é maior que {chute}")
    else:
        print(f"Parabens, você acertou o número aleatorio {aleatorio} com {tentativa} tentativas!")
        break
