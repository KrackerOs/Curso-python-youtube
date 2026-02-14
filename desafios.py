#Exercício 1: Faça um programa que mostre a mensagem "Olá Mundo!" na tela.
print("Olá Mundo!")
#Exercício 2: Faça um programa que peça o nome do usuário e mostre uma mensagem de boas-vindas.
nome = input("Qual é o seu nome?: ")
print("Olá", nome, "Seja bem vindo")

num1 = int(input('Digite um numero:'))
num2 = int(input('digite outro novamente outro numero: '))
s = num1 + num2
print ('A soma entre {} e {} é igual a {}'.format(num1, num2, s))

#Exercício 3

k = input('Digite algo: ')
print('O tipo primitivo desse valor é', type(k))
print('Só tem espaços?', k.isspace())
print('É um número?', k.isnumeric())
print('É alfabético?', k.isalpha())
print('É alfanumérico?', k.isalnum())
print('Está em maiúsculas?', k.isupper())
print('Está em minúsculas?', k.islower())
print('Está capitalizada?', k.istitle())