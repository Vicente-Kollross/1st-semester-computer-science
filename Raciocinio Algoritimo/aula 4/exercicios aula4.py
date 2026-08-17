#exercicio aula
soma = 0
contador = 0
print('digite um numero para calculo de media (ou 0 para sair)')
numero = int(input('digite um numero: '))
while numero != 0:
    soma = soma + numero
    numero = int(input('digite um numero: '))
    contador += 1
media = soma / contador
print(media)
#exercicio aula
#%%
cont = 1
user = "Vicente1234"
senha = "12345"
us = str(input("Digite o usuario"))
sen = str(input("Digite o senha"))
while (us != user or sen != senha) and cont <= 5:
    print("login ou senha invalidos, tente novamente")
    us = str(input("Digite o usuario"))
    sen = str(input("Digite o senha"))
    cont += 1
if cont >= 5:
    print("\nvocê passou da quantidade de tentativas possiveis, tente novamente mais tarde")
if us == user and sen == senha:
    print("\nLogando...")



#exercicio 1
multiplos = 3
while multiplos <= 100:
    print(f'numeros {multiplos}')
    multiplos += 3

#exercicios 2
numero = 10
while numero >= 0:
    print(f'contagem regressiva:{numero}')
    numero -= 1

#exercicio 3
soma = 0
numero2 = 1
while numero2 <= 100:
    if numero2 % 2 != 0:
        soma += numero2
    numero2 += 1
print(f'a soma dos numeros impares de 1 a 100 é {soma}')

#exercicio 4
from random import randint        #importei a a FUNÇAO randit (gerar numero aleatorio) da biblioteca RANDOM
numero_aleatorio = randint(1,100)
tentativas = 0
while True:
    numero = int(input(f'tente acertar o valor de 1 a 100 Digite um numero: \n'))
    tentativas += 1
    if numero > numero_aleatorio:
        print(f'chute um valor menor\n')
    elif numero < numero_aleatorio:
        print(f'chute um valor maior\n')
    elif numero == numero_aleatorio:
        print(f'você acertou em {tentativas} tentativas, fim\n')
        break



#exercicio 5
NUM = int(input('Digite um numero para ver sua tabuada: '))
i = 1
while i <= 10:
    resultado = NUM * i
    print(f'{NUM} x {i} = {resultado}')
    i += 1

#exercicio 6

inteiro = int(input('Digite um inteiro para ver a soma de seus digitos: '))
soma = 0
while inteiro > 0:
    x = inteiro % 10
    soma += x
    inteiro = inteiro // 10
print(soma)

#exercicio 7
#%%
a = 0
b = 1
numeros = int(input('digite a quantidade de numeros da sequencia fibonacci voce quer'))
contador = 2
print("0")
print("1")
while contador < numeros:
    contador += 1
    c = a + b
    a = b
    b = c
    print(c)

#exercicio 8
num = int(input('digite um numero inteiro'))
x = 2
primo = True
while x < num:
    if num % x == 0:
        primo = False
        break
    x += 1
print(f" o numero é primo? {primo}")

#exercicio9
celcius = -10
while celcius <= 100:
    fahrenheit = (celcius * (9 / 5) + 32)
    print(f"celcius :{celcius}") ; print(f"Fahrenheit :{fahrenheit:.0f}")
    celcius += 1

#exercicio9
from random import randint
numeroale = randint(1,100)

n = input("soma dos multiplos de 5 até...")
nume = 1
while nume != n:
    nume += 1
    if nume % 5 == 0:
        i += nume
print(i)
