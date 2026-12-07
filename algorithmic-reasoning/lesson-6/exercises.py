################ exercicio aula
print("digite numeros para fazer sua soma, media, verificar o maior e menor ")
vet = []
dig = -1
while dig != 0:
    dig = int(input('Digite um numero: '))
    vet.append(dig)
vet.pop()
tam = len(vet)
soma = 0
maior = vet[0]
menor = vet[0]

for i in range(0,tam):
    soma += vet[i]
    if vet[i] > maior:
        maior = vet[i]
    if vet[i] < menor:
        menor = vet[i]

media = soma/tam

print(f"soma = {soma}")
print(f"media = {media}")
print(f"menor = {menor}")
print(f"maior = {maior} ")

################ 1
import random
vetor = []
for i in range(20):
    vetor.append(random.randint(0,100))

print(vetor)

################ 2
vetor1 = []
for i in range(20):
    vetor1.append(i*5)
print(vetor1)

################ 3
N = int(input("digite o tamanho do vetor"))
vet4 = []
for i in range(N):
    valor = int(input("Digite o valor do elemento %d:" %(i+1)))
    vet4.append(valor)
print(vet4)

################ 4
vet5 = []
valor = int(input("   digite o valor do elemento, para adicionar na lista SÓ DE PARES \n   ( numero 0 para sair)\n"))
while valor != 0:
    if valor % 2 == 0:
        vet5.append(valor)
    elif valor % 2 == 1:
        print("a lista é só de pares animal")
    valor = int(input("   digite o valor do elemento, para adicionar na lista SÓ DE PARES \n( numero 0 para sair)"))
print(vet5)

################ 5
vet6 = [1,3,5,7,9]
for i in range(1, len(vet6)-1):
    print("sucessor", vet6[i-1])
    print("valor atual", vet6[i])
    print("antecessor", vet6[i+1])

################ 6
vet7 = [i + 1 for i in range(100)]
soma = 0
for i in range(50):
    soma += vet7[i] + vet7[99-i]
print(soma)