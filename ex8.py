'''8.	Crie um programa que leia três números
 e imprima o maior entre eles.'''

n1 = int(input('Digite o primero número: '))
n2 = int(input('Digite o segundo número: '))
n3 = int(input('Digite o terceiro número: '))

maior = n1

if n2 > maior:
    maior = n2

if n3 > maior:
    maior = n3

print("O maior número é:", maior)