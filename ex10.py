'''10.	Escreva um programa que peça uma palavra ao usuário e
 imprima essa palavra invertida.'''

palavra = input('Digite uma palavra: ')

# Inverte a palavra
palavra_invertida = palavra[::-1] #[::-1 significa comece do final 
#e vá até o início,de trás para frente]

# Mostra o resultado
print("Palavra invertida:", palavra_invertida)