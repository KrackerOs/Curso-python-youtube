a = int(input('Quantos dias o carro foi alugado?: '))
b = float(input('Quantos km foram rodados?: '))
Dias = a * 60
Km = b * 0.15
Total = Dias + Km
print('O tatal a paagar é de R${:.2f}'.format(Total))