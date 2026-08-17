x = 10 + 20
y = x + 20
z = x + y
print(f"x = {x}")
print(f"y = {y}")
print(f"z = {z}")
print(f'x + y + z = {x + y + z}')
# exercicio fixaçao 1 acima
t = 10
t = 5 + 20
print(f" o resultado de t é {t+t+5}")
#se uma variavel é subescrita a ultima é a que vale
t = 55/7
print(f"t = {t}")
h = 55//7
print(f"h = {h}")
#duas barras divide sem ,
#uma barra divide exato


x = 10
y = 20
soma = x + y
print(f"soma = {soma}")

#como eu fiz (2)
j = 10
antecessor = j - 1
sucessor = j + 1
print(f' antecessor de f : {antecessor} e sucessor de f : {sucessor} ')

#correçao
j = 10
antecessor = j - 1
sucessor = j + 1
print("antecessor: ", antecessor)
print("sucessor: ", sucessor)

#como eu fiz (3)
preço = 103
pagou = 150
troco = preço - pagou
print(f'o troco é de: {troco}')

#correçao    ( pelo jeito colocar entre { } da na mesma que finalizar a '' e colocar , )
valor_compra = 232
valor_pago = 250
troco = valor_pago - valor_compra
print("o troco é de:", troco)

#como eu fiz ( ta bem igual a coreçao ent n coloquei) (4)
valor_consumaçao = 370
valor_gorjeta = valor_consumaçao * 0.1
gorjeta = 0.15
print("a gorjeta é de:", valor_gorjeta)
# (9) = ao invez de colocar a % direto no valor_gorjeta, coloca uma gorjeta N%
print('a gorjeta é de:', valor_consumaçao * gorjeta )

#como eu fiz ( 5)
largura = 20.2
comprimento = 17.7
area = largura * comprimento
pavimentos = 5
print(f'a area é de : {area} m2')
#para variavel N de pavimentos (10)
print(f'a area é de {area * pavimentos} m2')

#como eu fiz (6)
largura = 20.2
comprimento = 17.7
area = largura * comprimento * 3
print(f'a area é de: {area} m2')

#como eu fiz (7)
idade_pedro = 10
idade_joao = 15
idade_lucas = 30
idade_matheus = 47
idade_clara = 17
média = (idade_pedro + idade_joao +idade_lucas + idade_matheus + idade_clara) / 5
print('a media da idade de pedro, joao, lucas, matheus e clara é de :', média)
#outra alternativa
print('a media das idades das 5 pessoas é :', (idade_pedro + idade_joao + idade_lucas + idade_matheus + idade_clara) / 5 )

#como eu fiz (8)
dias_no_ano = 365
meses_no_ano = 12
anos = 1
nascimento = 2008
idade = 2026 - nascimento
print('dias vividos:', idade * dias_no_ano)
print('meses vividos:', idade * meses_no_ano)
print('anos vividos:', idade * anos)