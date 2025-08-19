'''6.	Escreva um programa que peça um número ao 
usuário e informe se ele é par ou ímpar.'''

num = int(input('Digite um número: '))

if num % 2 == 0: 
    print("O número é par.")
else:
    print("O número é ímpar.")

#== é igual, % é resto da divisão. 
# num dividido por 2, 
# quando resto igual a zero é par e ao contrário é ímpar