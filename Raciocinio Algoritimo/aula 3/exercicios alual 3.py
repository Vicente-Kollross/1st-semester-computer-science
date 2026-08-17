#exerdcicio 1

canal = int(input(f'digite o canal que você está assistindo'))
if canal == 2:
    print(f'você está assistindo BANDEIRANTES')
elif canal == 4:
    print(f'você está assistindo SBT')
elif canal == 6:
    print(f'você está assistindo CNT')
elif canal == 7:
    print(f'você está assistindo RECORD')
elif canal == 9:
    print(f'você está assistindo CULTURA')
elif canal == 12:
    print(f'você está assistindo GLOBO')
else:
    print('você digitou um canal errado')

#exercicio 2
#%%
vendas = int(input(f'digite o valor da venda'))
if 0 < vendas <= 100:
    print(f'sua comissao é de {vendas * 0.05}')
elif  100 < vendas <= 500:
    print(f'sua comissao é de {vendas * 0.06}')
elif 500 < vendas <= 1000:
    print(f'sua comissao é de {vendas * 0.07}')
elif vendas > 1000:
    print(f'sua comissao é de {vendas * 0.08}')
elif vendas <= 0:
    print(f'então você não vendeu nada')

#exercicio 3
nota1 = float(input(f'digite sua 1ra nota'))
nota2 = float(input(f'digite sua 2da nota'))
nota3 = float(input(f'digite sua 3ra nota'))
media = (nota1 + nota2 + nota3) / 3
if 10 >= media >= 9:
    print(f'você passou, sua nota foi A')
elif 9 > media >= 7.5:
    print(f'você passou, sua nota foi B')
elif 6 > media >= 4:
    print(f'você reprovou, sua nota foi D')
elif 4 > media >= 0:
    print(f'você passou, sua nota foi C')
elif 7.5 > media >= 6:
    print(f'você reprovou, sua nota foi E')

#exercicio 4
salario = float(input(f'digite seu salario'))
if 0 < salario <= 1903.98:
    print(f'você é isento de imposto')
elif 1903.99 <= salario <= 2826.65:
    print(f'você tem que pagar {salario * 0.075} R$ de imposto')
elif 2826.66 <= salario <= 3751.05:
    print(f'você tem que pagar {salario * 0.15} R$ de imposto')
elif 3751.06 <= salario <= 4664.68:
    print(f'você tem que pagar {salario * 0.225} R$ de imposto')
else:
    print(f'você tem que pagar {salario * 0.275} R$ de imposto')
#%%
#exercicio 5
num1 = float(input(f'digite o primeiro numero'))
num2 = float(input(f'digite o segundo numero'))
num3 = float(input(f'digite o terceiro numero'))
if num1 <= num2 <= num3:
    print(f' a sequencia em ordem crescente é {num1 , num2 , num3}')
elif num1 <= num3 <= num2:
    print(f'a sequencia em ordem crescente é {num1 , num3 , num2}')
elif num2 <= num3 <= num1:
    print(f'a sequencia em ordem crescente é {num2, num3 , num1}')
elif num2 <= num1 <= num3:
    print(f'a sequencia em ordem crescente é {num2 , num1 , num3}')
elif num3 <= num2 <= num1:
    print(f'a sequencia em ordem crescente é {num3 , num2 , num1}')
else:
    print(f'a sequencia em ordem crescente é {num3, num1, num2}')
#jeito melhor
num1 = float(input(f'digite o primeiro numero'))
num2 = float(input(f'digite o segundo numero'))
num3 = float(input(f'digite o terceiro numero'))
if num1 > num2:
    num1, num2 = num2, num1
if num1 > num3:
    num1, num3 = num3, num1
if num2 > num3:
    num2, num3 = num3, num2
print(f"a ordem crescente é {num1}, {num2}, {num3}")

#exercicio 6
jogador1 = input('jogue pedra papel ou tesoura')
jogador2 = input('jogue pedra papel ou tesoura')
if jogador1 == jogador2:
    print('empate')
elif jogador1 == 'pedra' and jogador2 == 'tesoura' or \
        jogador1 == 'tesoura' and jogador2 == 'papel' or \
        jogador1 == 'papel' and jogador2 == 'pedra':
    print('jogador a venceu')
else:
    print('jogador b venceu')

#exercicio 7
perguntas = [
    'Telefonou para a vítima? [s ou n] ?'
    ,'Esteve no local do crime? [s ou n] ?'
    ,'Mora perto da vítima? [s ou n] ?'
    ,'Tinha algum dívida com a vítima? [s ou n] ?'
    ,'Já trabalhou com a vítima? [s ou n] ?'
]
sim = 0
for pergunta in perguntas:
    if input(pergunta) == 's':
       sim += 1
if sim in [2,3]:
    print('suspeito')
elif sim == 4:
    print('cumplice')
elif sim == 5:
    print('assasino')
else:
    print('inocente')

#exercicio 8
P1 = str(input('O evento é profissional ou lazer?'))
P2 = str(input('É com amigos ou familia?'))
P3 = str(input('Faz calor ou frio?'))
P4 = str(input('O evento é em uma cachara, cidade ?'))
P5 = str(input('De dia ou de noite?'))
frase_F = 'Vá:'
if P1 == 'profissional':
    frase_F += 'bem vestido, '
if P1 == 'lazer':
    frase_F += 'com roupas confortaveis, '
if P2 == 'amigos':
    frase_F += 'com roupas estilosas, '
if P2 == 'familia':
    frase_F += 'com estilo de familia, '
if P3 == 'calor':
    frase_F += 'que sejam frescas, '
if P3 == 'frio':
    frase_F += 'que sejam quentes, '
if P4 == 'chacara':
    frase_F += 'estilo agroboy, '
if P4 == 'cidade':
    frase_F += 'roupas nipe capital, '
if P5 == 'dia':
    frase_F += 'roupas de céu azul.'
if P5 == 'noite':
    frase_F += 'roupas da noite paulista.'
print('\n', frase_F)