from typing import Any


def exibir_historico(lista_):
    print(f'\n=== LISTA DE TAREFAS ===')
    for i, t in enumerate(lista_):
        print(f'{i + 1}. {t}')
    print('===========================\n')

def resposta_em_numero():
    try:
        num = int(x)
        print('Continuando...')
    except ValueError:
        print('Caractere invalido\n')

lista = []
while True:
    x = int(input('1. Adicionar Tarefa, 2. Listar, 3. Remover\n'))
    resposta_em_numero()

    if x == 1:
        tarefa = str(input('Qual tarefa deseja adicionar?\n'))
        lista.append(tarefa)
        print('Tarefa adicionada com sucesso!\n')
    elif x == 2:
        if len(lista) == 0:
            print('A lista está vazia!\n')
        else:
            exibir_historico(lista)
    elif x == 3:
        indice = int(input('Insira o numero da lista que quer remover\n'))
        if 0 < indice < len(lista):
            resposta_em_numero()
            lista.pop(indice - 1)
            print('Tarefa removida com sucesso!\n')
        else:
            print('numero invalido na lista')
