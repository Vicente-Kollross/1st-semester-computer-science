def camada_aplicacao(dado):
    dado_encapsulado = f"[APLICAÇÃO] {dado}"
    print(f"Aplicação:    {dado_encapsulado}")
    return dado_encapsulado

def camada_apresentacao(dado):
    dado_encapsulado = f"[APRESENTAÇÃO] {dado}"
    print(f"Apresentação: {dado_encapsulado}")
    return dado_encapsulado

def camada_sessao(dado):
    dado_encapsulado = f"[SESSÃO] {dado}"
    print(f"Sessão:       {dado_encapsulado}")
    return dado_encapsulado

def camada_transporte(dado):
    dado_encapsulado = f"[TRANSPORTE] {dado}"
    print(f"Transporte:   {dado_encapsulado}")
    return dado_encapsulado

def camada_rede(dado, origem, destino):
    dado_encapsulado = f"[REDE orig:{origem} dest:{destino}] {dado}"
    print(f"Rede:         {dado_encapsulado}")
    return dado_encapsulado

def camada_enlace(dado):
    dado_encapsulado = f"[ENLACE] {dado}"
    print(f"Enlace:       {dado_encapsulado}")
    return dado_encapsulado

def camada_fisica(dado):
    dado_texto = f"[FÍSICA] {dado}"
    print(f"Física:       {dado_texto}")

    binario = ' '.join(format(ord(char), '08b') for char in dado_texto)
    print(f"\n--- QUADRO FINAL EM BINÁRIO (PRONTO PARA TRANSMISSÃO) ---")
    print(binario)
    return binario




def desencapsular_fisica(quadro_binario):
    bytes_binarios = quadro_binario.split(' ')
    texto = ''.join(chr(int(b, 2)) for b in bytes_binarios)

    dado_limpo = texto.replace("[FÍSICA] ", "", 1)
    print(f"Física:       {texto}")
    return dado_limpo

def desencapsular_enlace(dado):
    dado_limpo = dado.replace("[ENLACE] ", "", 1)
    print(f"Enlace:       {dado}")
    return dado_limpo

def desencapsular_rede(dado):
    print(f"Rede:         {dado}")
    dado_limpo = dado.split("] ", 1)[1]
    return dado_limpo

def desencapsular_transporte(dado):
    dado_limpo = dado.replace("[TRANSPORTE] ", "", 1)
    print(f"Transporte:   {dado}")
    return dado_limpo

def desencapsular_sessao(dado):
    dado_limpo = dado.replace("[SESSÃO] ", "", 1)
    print(f"Sessão:       {dado}")
    return dado_limpo

def desencapsular_apresentacao(dado):
    dado_limpo = dado.replace("[APRESENTAÇÃO] ", "", 1)
    print(f"Apresentação: {dado}")
    return dado_limpo

def desencapsular_aplicacao(dado):
    dado_limpo = dado.replace("[APLICAÇÃO] ", "", 1)
    print(f"Aplicação:    {dado}")
    return dado_limpo




dispositivos = ["#B", "%s", "9g"]
origem = "#B"
destino = "%5"

dado_inicial = input("Digite o dado a ser transmitido: ")

print("=" * 35)
print(f" TRANSMITINDO '{dado_inicial}' DE {origem} PARA {destino}")
print("=" * 35)

# Processo de Envio (Top-Down: Aplicação -> Física)
d1 = camada_aplicacao(dado_inicial)
d2 = camada_apresentacao(d1)
d3 = camada_sessao(d2)
d4 = camada_transporte(d3)
d5 = camada_rede(d4, origem, destino)
d6 = camada_enlace(d5)
quadro_transmitido = camada_fisica(d6)

print("\n" + "=" * 50)
print(f" RECEBENDO O QUADRO NO DISPOSITIVO DESTINO ({destino})")
print("=" * 50)

# Processo de Recebimento (Bottom-Up: Física -> Aplicação)
r1 = desencapsular_fisica(quadro_transmitido)
r2 = desencapsular_enlace(r1)
r3 = desencapsular_rede(r2)

if r3:
    r4 = desencapsular_transporte(r3)
    r5 = desencapsular_sessao(r4)
    r6 = desencapsular_apresentacao(r5)
    dado_final = desencapsular_aplicacao(r6)

    print("\n" + "-" * 43)
    print(f"SUCESSO! Dado recuperado no destino: '{dado_final}'")
    print("-" * 43)