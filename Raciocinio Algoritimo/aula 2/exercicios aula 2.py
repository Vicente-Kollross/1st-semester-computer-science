pi = 3.141592653
ano = 1897
print(f'o ano é {ano}')
print(f'o pi é {pi}')
print(f'o pi é {pi:.3f}')  # :.xf x= numero de casas que vc quer q apareça dps da virgula

num = input(' digite um numero')
valor = input(' digite o preço do produto')
print(f'o produto {num} tem o valor {valor}')

#exercicio 1
nome_pessoa = input('digite o nome da pessoa')
seu_nome = input('digite o seu nome')
if nome_pessoa == seu_nome:
    print('o nome da pessoa é igual ao seu nome')
else:
    print('o nome da pessoa é diferente de seu nome')

# teste (fiz sozinho) int (inteiro) float(numero real( quebrado)  caractere (char ) str (char [])
largura = input('digite o largura do bloco')
altura = float(input('digite o altura do bloco'))
comprimento = input('digite o comprimento do bloco')
largura = float(largura)  #typeCast (conversação de tipo) ( DA PRA COLOCAR DIRETO) exemplo = altura
comprimento = float(comprimento)
print('a area em m3 do bloco é de', comprimento * largura * altura)

#exercicio 2
letra = str(input('digite uma letra'))
if letra == "A" or letra == "a" or letra == "e" or letra == "E" or letra == "i" or letra == "I" or letra == "o" or letra == "O" or letra == "u" or letra == "U":
    print('a letra é uma VOGAL')
else:
    print(' a letra é uma consoante')

#exercicio 3
dia = int(input('digite o dia da semana (1,2,3,4,5,6,7) = '))

if dia == 1:
    print('Hoje é domingo')
if dia == 2:
    print('hoje é segunda')
if dia == 3:
    print('hoje é terça')
if dia == 4:
    print('hoje é quarta')
if dia == 5:
    print('hoje é quinta')
if dia == 6:
    print('hoje é sexta')
if dia == 7:
    print('hoje é sabado')
#if dia != '1;2;3;4;5;6;7':
#print('valor invalido')         (daria certo tb) = para todos que não forem esses = valor invalido
if dia < 1 or dia > 7:
    print('valor invalido')
# daria para colocar elif do 2 ao 7 (dai ele iria comparar o 1 só com 1 e não com todos) ou fazer um if para menores e maiores que (1 a 7)

#exercicio 5 e 4
num1 = int(input('digite um numero'))
num2 = int(input('digite outro numero'))
if num1 > num2:
    print(f'o maior numero é {num1}')
    print(f'o menor numero é {num2}')
else:
    print(f'o maior numero é {num2}')
    print(f'o menor numero é {num1}')

#exercicio 6 (tentei fzr com divisao mas não da, pq anos q terminam em 00 e divididos por 4, não são todos bissextos, apenas os divididos por 400)
ano_hoje = int(input('digite um ano qualquer:'))
if (ano_hoje % 4 == 0 and ano_hoje % 100 != 0) or (ano_hoje % 400 == 0):
    print(f'esse ano é bissexto')
else:
    print(f'esse ano não é bissexto')

#exercicio 7
numero = int(input('digite um numero'))
if numero % 2 == 0:
    print(f' esse numero é par')
else:
    print('esse numero é impar')

#exercicio 8
num_aleat = int(input('digite um numero N qualquer'))
num_N = int(input('digite um numero para testar se é mutiplo de N'))
if num_aleat % num_N == 0:
    print(f'o numero {num_aleat} é multiplo de {num_N}')
else:
    print(f'o numero {num_aleat} NÂO é multiplo de {num_N}')

#exercicio 9
nota_1 = float(input('digite a primeira nota'))
nota_2 = float(input('digite a segunda nota'))
nota_3 = float(input('digite a terceira nota'))
media = float(nota_1 + nota_2 + nota_3) / 3
print(f' a media foi de {media}')
if media >= 7:
    print(f'o aluno ficou acima da media')
if media < 7:
    print(f'o aluno ficou abaixo da media')

#exercicio 10
nome_1 = str(input('digite o nome da primeira pessoa'))
nome_2 = str(input('digite o nome da segunda pessoa'))
idade_1 = int(input('digite o idade da primeira pessoa'))
idade_2 = int(input('digite o idade da segunda pessoa'))
if idade_1 > idade_2:
    print(f'a primeira pessoa é mais velha')
if idade_2 > idade_1:
    print(f'a segunda pessoa é mais velha')
if idade_1 == idade_2:
    print(f'as idades das duas pessoas sao iguais')
if len(nome_1) > len(nome_2):
    print(f'o nome da 1 pessoa é maior')
if len(nome_2) > len(nome_1):
    print(f'o nome da 2 pessoa é maior')
if len(nome_1) == len(nome_2):
    print(f'o nome da 1 pessoa é maior')

#exercicio 11
login = "vicentefk"
senha = "12345"
login_x = str(input('login :'))
senha_x = str(input('senha :'))
acertos = 0
if login == login_x:
    acertos = acertos + 1
if senha == senha_x:
    acertos = acertos + 1
if acertos == 2:
    print('Seu login é valido')
else:
    print('usuario ou senha estão incorretos')

#exercicio 12
ano_pessoa = int(input('digite seu ano de nascimento'))
idade_pessoa = 2026 - ano_pessoa
if idade_pessoa >= 16:
    print(f'você pode votar')
else:
    print(f'você não pode voltar, falta {16 - idade_pessoa} ano(s)')

#exercicio 13
idade_nascimento = int(input('digite seu ano de nascimento'))
idade_sangue = 2026 - idade_nascimento
if 18 <= idade_sangue <= 59:
    print(f'você pode doar sangue')
if idade_sangue >= 60:
    print(f'voce já passou da idade de doar sangue')
if idade_sangue <= 17:
    print(f'você é muito novo para doar sangue')

#exercicio 14
macas = int(input(f'informe o numero de maças que você quer comprar'))
if macas < 12:
    print(f'o preço vai ficar {macas * 0.30}')
if macas >= 12:
    print(f'o preço vai ficar {macas * 0.25}')

