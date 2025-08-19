'''7.	Faça um programa que receba o nome e a idade do usuário, 
e imprima uma frase dizendo: "Olá, [nome]! Você tem [idade] anos."'''

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

print('Olá, {}! Você tem {} anos.'. format ( nome ,idade ))