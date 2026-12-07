import random

mat1 = []
for i in range(0,2):
    mat1.append([])
    for j in range(0,2):
        mat1[i].append(random.randint(0,100))
for i in range(0,2):
    for j in range(0,2):
        print(mat1[i][j], end = " ")
    print("")

print("\n")

mat2 = []
for i in range(0,3):
    mat2.append([])
    for j in range(0,3):
        mat2[i].append(random.randint(0,100))

for i in range(0,3):
    for j in range(0,3):
        print(mat2[i][j], end = " ")
    print("")

print("\n")

mat3 = []
for i in range(0,5):
    mat3.append([])
    for j in range(0,5):
        mat3[i].append(random.randint(0,100))

for i in range(0,5):
    for j in range(0,5):
        print(mat3[i][j], end = " ")
    print("")


#jeito de imbecil
print("\nsoma das colunas da matriz 5x5")
coluna = 0
resultado = 0
resultado1 = 0
resultado2 = 0
resultado3 = 0
resultado4 = 0
for i in range(0,5):
    soma = [mat3[coluna][0], mat3[coluna][1], mat3[coluna][2], mat3[coluna][3], mat3[coluna][4]]
    coluna += 1
    resultado += soma[0]
    resultado1 += soma[1]
    resultado2 += soma[2]
    resultado3 += soma[3]
    resultado4 += soma[4]
print(f"{resultado} {resultado1} {resultado2} {resultado3} {resultado4}")


#tesao supremo
print("\nsoma das colunas")
for i in range(0,5):
    somas = 0
    for j in range(0,5):
        somas += mat3[j][i]
    print(f"{somas}", end = " ")



print("\n\nmaior elemento da matriz")
max = mat3[0][0]
for i in range(0,5):
    s = 0
    for j in range(0,5):
        s+= mat3[i][j]
        if mat3[i][j] > max:
            max = mat3[i][j]
print(max)



print("\nsoma da diagonal")
diagonal = 0
for i in range(0,5):
    for j in range(0,5):
        if i == j:
            diagonal += mat3[i][j]
print(diagonal)


mat4 = []
for i in range(0,5):
    mat4.append([])
    for j in range(0,7):
        mat4[i].append(random.randint(0,100))
for i in range(0,5):
    for j in range(0,7):
        print(mat4[i][j], end = " ")
    print("")

print("\na media e maior elemento das colunas da matriz 5x7")
for i in range(0,7):
    somas = 0
    media = 0
    max = mat4[0][0]
    for j in range(0,5):
        somas += mat4[j][i]
        media = somas/7
        if mat4[j][i] > max:
            max = mat4[j][i]
    print(f"{media:.2f}", end = " ")
    print(f"{max}")


mat5 = []
for i in range(0,50):
    mat5.append([])
    for j in range(0,50):
        mat5[i].append(random.randint(0,100))

#print("\nmatriz 50x50")
    diagp = 0
    diags = 0
    media = 0
for i in range(0,50):
    for j in range(0,50):
        if i == j:
            diagp += mat5[i][j]
        if i + j == 49:
            diags += mat5[i][j]
    media = (diagp + diags)/100
print(f"\nmedia das diagonais da matriz 50x50: {media:.2f}")




    
print("\n\ncampo minado")

campominado = []
for i in range(0,5):
    campominado.append([])
    for j in range(0,5):
        campominado[i].append(' ')
posiçoes = []
for i in range(0,5):
    for j in range(0,5):
        posiçoes.append((i,j))
num_bombas = 5
posiçoes_bombas = random.sample(posiçoes, num_bombas)
for bomba in posiçoes_bombas:
    i, j = bomba
    campominado[i][j] = 'X'
for i in range(0,5):
    for j in range(0,5):
        print(campominado[i][j], end = "|")
    print("")


print("\n\ncampo minado com função")
def gerar_campo(tamanho, bombas):
    campo = []
    for i in range(tamanho):
        linha = []
        for j in range(tamanho):
            linha.append(' ')
        campo.append(linha)
    
    colocadas = 0
    while colocadas < bombas:
        i = random.randint(0, tamanho - 1)
        j = random.randint(0, tamanho - 1)
        if campo[i][j] != 'X':
            campo[i][j] = 'X'
            colocadas += 1
    return campo

def imprimir_campo(campo):
    for i in range(len(campo)):
        for j in range(len(campo[i])):
            print(campo[i][j], end=" | ")
        print("\n" + "-" * (len(campo[i]) * 4 - 1))

campo = gerar_campo(5, 5)
print("Campo Minado:")
imprimir_campo(campo)