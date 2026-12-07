# 1. Vetor de 20 elementos aleatórios (0 a 99)
import random
vetor_aleatorio = []
for i in range(20):
	vetor_aleatorio.append(random.randint(0, 99))
print('Vetor aleatório:', vetor_aleatorio)



# 2. Vetor de 20 elementos incrementando de 5 em 5
vetor_incremento = []
valor = 0
for i in range(20):
	vetor_incremento.append(valor)
	valor += 5
print('Vetor incremento de 5 em 5:', vetor_incremento)



# 3. Vetor com N elementos digitados pelo usuário
N = int(input('Digite o valor de N: '))
vetor_usuario = []
for i in range(N):
	elemento = int(input(f'Digite o elemento {i+1}: '))
	vetor_usuario.append(elemento)
print('Vetor digitado pelo usuário:', vetor_usuario)



# 4. Vetor com N elementos pares digitados pelo usuário
N = int(input('Digite o valor de N para pares: '))
vetor_pares = []
cont = 0
while cont < N:
	elemento = int(input(f'Digite o elemento par {cont+1}: '))
	if elemento % 2 == 0:
		vetor_pares.append(elemento)
		cont += 1
	else:
		print('O número não é par, tente novamente.')
print('Vetor de pares:', vetor_pares)



# 5. Para cada posição [i], imprima valor, antecessor e sucessor
print('Valor, antecessor e sucessor do vetor aleatório:')
for i in range(len(vetor_aleatorio)):
	atual = vetor_aleatorio[i]
	if i > 0:
		antecessor = vetor_aleatorio[i-1]
	else:
		antecessor = None
	if i < len(vetor_aleatorio) - 1:
		sucessor = vetor_aleatorio[i+1]
	else:
		sucessor = None
	print(f'Posição {i}: value={atual}, antecessor={antecessor}, sucessor={sucessor}')



# 6. Soma dos elementos opostos de um vetor de 100 elementos
vetor_100 = [i for i in range(100)]
somas_opostas = []
print('Vetor de 100 elementos:', vetor_100)
for i in range(50):
	soma = vetor_100[i] + vetor_100[99-i]
	somas_opostas.append(soma)
print('Somas dos elementos opostos:', somas_opostas)



# 7. Média e desvio padrão de um vetor
soma = 0
for i in range(len(vetor_aleatorio)):
	soma += vetor_aleatorio[i]
media = soma / len(vetor_aleatorio)
soma_quadrados = 0
for i in range(len(vetor_aleatorio)):
	soma_quadrados += (vetor_aleatorio[i] - media) ** 2
desvio_padrao = (soma_quadrados / len(vetor_aleatorio)) ** 0.5
print(f'Média: {media}, Desvio padrão: {desvio_padrao}')



# 8. Vetor aleatório, soma dos pares, soma dos múltiplos de 5, vetor múltiplos de 10
vetor_rand = []
for i in range(20):
	vetor_rand.append(random.randint(0, 99))
soma_pares = 0
soma_mult_5 = 0
multiplos_10 = []
for i in range(len(vetor_rand)):
	if vetor_rand[i] % 2 == 0:
		soma_pares += vetor_rand[i]
	if vetor_rand[i] % 5 == 0:
		soma_mult_5 += vetor_rand[i]
	if vetor_rand[i] % 10 == 0:
		multiplos_10.append(vetor_rand[i])
print('Vetor aleatório:', vetor_rand)
print('Soma dos pares:', soma_pares)
print('Soma dos múltiplos de 5:', soma_mult_5)
print('Vetor de múltiplos de 10:', multiplos_10)



# 9. Dois vetores de 5 elementos, terceiro vetor soma
vetor1 = []
vetor2 = []
for i in range(5):
	vetor1.append(int(input(f'Digite o elemento {i+1} do vetor 1: ')))
for i in range(5):
	vetor2.append(int(input(f'Digite o elemento {i+1} do vetor 2: ')))
vetor_soma = []
for i in range(5):
	vetor_soma.append(vetor1[i] + vetor2[i])
print('Vetor 1:', vetor1)
print('Vetor 2:', vetor2)
print('Vetor soma:', vetor_soma)



# 10. Divida vetor de 20 elementos em dois de 10
vetor_20 = []
for i in range(20):
	vetor_20.append(random.randint(0, 99))
subvetor1 = []
subvetor2 = []
for i in range(10):
	subvetor1.append(vetor_20[i])
for i in range(10, 20):
	subvetor2.append(vetor_20[i])
print('Vetor de 20:', vetor_20)
print('Subvetor 1:', subvetor1)
print('Subvetor 2:', subvetor2)

