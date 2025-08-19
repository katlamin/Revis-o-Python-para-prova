'''4.	Faça um programa que pergunte o salário do funcionário e
imprima o valor do aumento de 15% sobre o salário atual.'''

salario_atual = float(input('Qual é o valor do seu salário: '))
percentual = 15 / 100  # ou simplesmente 0.15
calculo = salario_atual * 0.15
novo_salario = salario_atual + calculo
print('O seu salário atual é:', 'R$', novo_salario)



