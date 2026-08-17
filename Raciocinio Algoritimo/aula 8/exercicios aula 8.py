print("Hello World\n")


def max_(vetor):
    maior = vetor[0]
    for elemento in vetor:
        if elemento > maior:
            maior = elemento
    return maior


def min_(vetor):
    menor = vetor[0]
    for elemento in vetor:
        if elemento < menor:
            menor = elemento
    return menor


def invert1(vetor):
        x = len(vetor)
        n_vet = []
        for e in range(x - 1, -1, -1):
            n_vet.append(vetor[e])

        return n_vet
#poderia ser
# def invert(vetor):
    #  i = 0
    #  j = len(vetor) - 1
    #  while i < j:
    #      temp = vetor[i]
    #      vetor[i] = vetor[j]
    #      vetor[j] = temp
    #      i += 1
    #      j -= 1
# return vetor


def minusculo(vetor):
    vetor = [i.lower() for i in vetor]
    return vetor


def maiusculo(vetor):
    vetor = [i.upper() for i in vetor]
    return vetor


def validar_numero(texto):
    tam = len(texto)
    for i in range(0, tam):
        ascii = ord(texto[i])
        if ascii < 48 or ascii > 57:
            return False
    return True

def validar_texto(texto):
    tam = len(texto)
    for i in range(0, tam):
        ascii = ord(texto[i])
        if ascii < 65 or ascii > 165:
            return False
    return True

def ordenar(vetor):
    n_vet = vetor[:]
    n = len(n_vet)
    for i in range(n):
        menor_idx = i  #posiçao do menor elemento
        for j in range(i + 1, n):
            if n_vet[j] < n_vet[menor_idx]:
                menor_idx = j
        # Troca o menor encontrado com o elemento da posição i
        temp = n_vet[i]
        n_vet[i] = n_vet[menor_idx]
        n_vet[menor_idx] = temp
    return n_vet

# Versão alternativa usando .append e .remove (não universal)
#def ordenar(vetor):
#    n_vet = []
#    temp = vetor[:]
#    while temp:
#       menor = temp[0]
#        for elemento in temp:
#            if elemento < menor:
#                menor = elemento
#        n_vet.append(menor)
#        temp.remove(menor)
#    return n_vet

def existe(vetor, elemento):
    for e in vetor:
        if e == elemento:
            return True
    return False
    
def dev_padrao(vetor):
    soma = 0
    soma2 = 0
    for elemento in vetor:
        soma += elemento
    media = soma / len(vetor)
    for elemento2 in vetor:
        diff = elemento2 - media
        soma2 += diff ** 2
    desvio = (soma2 / len(vetor)) ** 0.5
    return media, desvio

def concatena_(vetor1, vetor2):
    resultado = []
    for elemento in vetor1:
        resultado.append(elemento)
    for elemento in vetor2:
        resultado.append(elemento)
    return resultado
    
             

vet2 = ["Vai Se FODer"]
vet = [-10, 3, 5, 6, 8, 10, 300, 1, 2, 6]
print("o maior elemento do vetor é", max_(vet))
print("o menor elemento do vetor é", min_(vet))
vet1 = invert1(vet)
print("o vetor invertido é", vet1)
print("o vetor em minusculo é", minusculo(vet2))
print("o vetor em maiusculo é", maiusculo(vet2))
numero = input("digite um numero")
print(f"verificar se é digito {numero} é um numero = {validar_numero(numero)}")
print(f"o elemento {numero!r} existe no vetor = {existe(vet, int(numero))}")
entradas = ["123", "45", "+78", "1234", "5,67", "abc", "12.3.4", "--5"]
for e in entradas:
    print("verificando num")
    print(f'{e!r} → {validar_numero(e)}')

for i in entradas:
    print("verificando char")
    print(f"{i!r} → {validar_texto(i)} ")

vet6 = ordenar(vet)
print("o vetor ordenado é", vet6)
print("a media e o desvio padrão do vetor é", dev_padrao(vet))
print("a concatenação dos vetores é", concatena_(vet, vet2))