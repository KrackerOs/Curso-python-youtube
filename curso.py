print ("Estou aprendendo Python")

print (7 + 5)

print ("Olá", 5) #Virgula é usado para junção de letras e numeros

# = Recebe, ou seja, é usado para atribuir um valor a uma variável. Por exemplo, nome = "Maria" significa que a variável nome recebe o valor "Maria". A partir disso, podemos usar a variável nome para acessar o valor "Maria" em outras partes do código.
#Variaveis são objetos que armazenam valores, e que podem ser usados posteriormente no código.
nome = "Maria"
idade = 40
peso = 75.8
print (nome,idade,peso) #Não precisa colocar aspas nesta parte pois idade e peso são numeros, e nome é uma string, ou seja, um texto. O Python entende que nome é um texto e idade e peso são numeros, por isso não precisa colocar aspas.

#Parte 2 


#Input é usado para receber dados do usuário, ou seja, para o usuário digitar algo e o programa armazenar esse valor em uma variável.
#Print = Escreva, Input = Leia
nome = input("Qual é o seu nome? ")
idade = input("Qual é a sua idade? ")
peso = input("Qual é o seu peso? ")
print (nome,idade,peso)

#Desafios gustavo Guanabara
#Desafio 1: Crie um programa que leia o nome de uma pessoa e mostre uma mensagem de boas-vindas.
nome = input("Qual é o seu nome? ")   
print ("Olá", nome , "Seja bem-vindo ao curso de python do Gustavo Guanabara!")
#Desafio 2: Crie um programa que leia a idade de uma pessoa e mostre se ela é maior ou menor de idade.
dia = input("Dia?")
mes = input("Mês?")
ano = input("Ano?")
print("Você nasceu no dia", dia, "Do mês", mes, "E do ano" , ano)

#Desafio 3: Crie um script pytho que leia dois numeros e tente mostrar a some entre eles.
num1 = int(input("Digite o numero:"))
num2 = int(input("Digite o segundo numero:"))
s = num1 + num2
print('A soma é: ', s )
#Int = usado para converter uma string em um numero inteiro, ou seja, para transformar um texto em um numero. Isso é necessário porque o input sempre retorna uma string, mesmo que o usuário digite um numero. Então, para poder fazer a soma, é preciso converter os valores para numeros inteiros.
#Float = usado para converter uma string em um numero decimal, ou seja, para transformar um texto em um numero com casas decimais. Isso é necessário porque o input sempre retorna uma string, mesmo que o usuário digite um numero decimal. Então, para poder fazer a soma, é preciso converter os valores para numeros decimais.
#Resumidamente, Float = numeros quebrados
#Bool = Valores lógicos, ou seja, verdadeiro ou falso. É usado para representar situações que podem ser verdadeiras ou falsas, como por exemplo, "O céu é azul?" Essa pergunta pode ser respondida com verdadeiro (True) ou falso (False). O Bool é muito utilizado em estruturas de controle de fluxo, como if e while, para tomar decisões com base em condições.
#Str = usado para representar texto, ou seja, uma sequência de caracteres. É usado para armazenar e manipular texto em um programa. Por exemplo, nome = "Maria" é uma variável do tipo string que armazena o texto "Maria". O str é muito utilizado para trabalhar com dados textuais, como nomes, endereços, mensagens, etc.
#Int = 1, 4, 5 ,10
#Float = 1.5, 3.14, 0.5
#Bool = True, False
#Str = "Olá", "Python", "Gustavo Guanabara"
#Segundo jeito de fazer a soma
num1 = int(input("Digite o numero:"))
num2 = int(input("Digite o segundo numero:")) 
s = num1 + num2
print('A soma é{}'.format(s) )

#Desafio 4

num1 = int(input("Digite um numero:"))
num2 = int(input('Digite outro'))
#print('a soma entre', num1 , 'e', num2, 'é igual a', s)
print('A some entre {} e {} é igual a {}'.format(num1, num2, s))
#{} = É tipo um x, ou seja, um espaço reservado para um valor que será inserido posteriormente. Ele é usado em conjunto com o método format() para substituir os {} por valores específicos. No exemplo acima, os {} são usados para indicar onde os valores de num1, num2 e s devem ser inseridos na string. O método format() é então usado para passar os valores dessas variáveis e substituir os {} na string pelo valor correspondente. Dessa forma, a string resultante será algo como "A soma entre 5 e 10 é igual a 15", dependendo dos valores de num1, num2 e s.
#.format() = é um método de string que permite formatar uma string de forma mais flexível e poderosa. Ele é usado para substituir os {} em uma string por valores específicos, que podem ser passados como argumentos para o método format(). No exemplo acima, o método format() é usado para substituir os {} na string 'A soma entre {} e {} é igual a {}' pelos valores das variáveis num1, num2 e s, respectivamente. O método format() também permite especificar a formatação dos valores, como por exemplo, o número de casas decimais para um número float, ou a largura mínima para um número inteiro.
