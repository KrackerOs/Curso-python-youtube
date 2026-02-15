a = int(input(' digite um numero: '))
Dobro = a*2
Triplo = a*3
Raiz = a**(1/2)
print('Analisando, o dobro de {}, é igual a {}'.format(a, Dobro))
print('Analisando a segunda parte, o triplo de {}, é {}'.format(a, Triplo))
print('Analisando a ultima parte, a raiz quadrada de {}, é igual a {}'.format(a, Raiz))

#Exercício 2

nota1 = float(input('Digite a primeira média: '))
nota2 = float(input('Digite a segunda média: '))
media = (nota1 + nota2) / 2
print('Somando as medias de {} e {}, o valor total da média é {}'.format(nota1, nota2, media))

#Exercício 3

a = float(input('Digite os metros: '))
cm = a*100
mm = a*1000
print('Fazendo a conversão de {}, que no caso é metros, em convertendo em cm fica {}, já em mm fica {}'.format(a, cm, mm))

#Exercício 4

a = int(input('Digite um numero:'))
tabuada = a*1, a*2, a*3, a*4, a*5, a*6, a*7, a*8, a*9, a*10
print('A tabuada de {} é: \n {} \n {} \n {} \n {} \n {} \n {} \n {} \n {} \n {}'.format(a, tabuada[0], tabuada[1], tabuada[2], tabuada[3], tabuada[4], tabuada[5], tabuada[6], tabuada[7], tabuada[8], tabuada[9],))

#Exercício 5

a = float(input('Digite a quantidade de dinheiro em real:'))
dolar = a*5.22
print('Convertendo o valor de {} em real, chegamos ao resultado de {} em dolar'.format(a, dolar))

#Exercício 6

larg = float(input('Largura da parede: '))
alt = float(input('Altura da parede: '))

area = larg * alt
tinta = area / 2

print('Sua parede tem a dimensão de {}x{} e sua área é de {}m².'.format(larg, alt, area))
print('Para pintar essa parede, você precisará de {}l de tinta.'.format(tinta))

a = int(input('Digite um numero: '))
Desconto = a%5
print('O valor de desconto de  {} é {}'.format(a, Desconto))

#Exercício repitido

a = int(input('digite um numero: '))
Sucessor = a + 1
Antecessor = a - 1
print('O sucessor de {} é {}, já o abtecessor é {}'.format(a, Sucessor, Antecessor))

#Exercício 7

a = float(input('Digite o salário do funcionario: '))
Aumento = a + (a * 15 / 100)
print('O aumento de {} é {}'.format(a, Aumento))

#Exercício 8

a = float(input('Digite a temperatura em Celsius: '))
Temperatura = ((9*a)/5) + 32
print('A temperatura de {}°C, convertida para Fahrenheit é {}'.format(a, Temperatura))