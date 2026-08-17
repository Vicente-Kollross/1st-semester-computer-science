# JOGO DO EMPREENDEDOR
#link do FLUXOGRAMA         https://excalidraw.com/#json=WlKvrQcPhrdaLnVGsV1PJ,uJF-Gq3cAz3c31pDzN-rmA
#grupo7 Vicente, Joao Dib, Gustavo Vilela, Vitor Bonfim, João Zupeli

dinheiro = 10000
felicidade = 50

print(" JOGO DO EMPREENDEDOR – COMEÇO DA SUA JORNADA")
print(f"Você largou seu emprego e decide começar a investir e empreender... Você tem seu: Dinheiro inicial: {dinheiro} e Felicidade inicial: {felicidade} faça boas escolhas e se torne um jovem feliz e de sucesso")

print("Primeira escolha:")
print("1 - Abrir uma lavanderia (- 10.000)")
print("2 - Investir na bolsa (- 2.000) ")
escolha1 = input("Escolha (1/2): ")

#LAVANDERIA
if escolha1 == "1":
    dinheiro -= 10000
    print("\nVocê abriu uma lavanderia. Lucro inicial: +2000")
    dinheiro += 2000

    print("\nAs filas estão enormes. Invista em algo para melhorar isso?")
    print("1 - Comprar mais máquinas (-2000)")
    print("2 - Investir em bancos (-500)")
    sub = input("Escolha (1/2): ")

    if sub == "1":
        dinheiro -= 2000
        dinheiro += 15000
        felicidade += 10
        dinheiro += 10000
        print("\n Os clientes ficaram felizes, sua lavenderia só escalou...( + 15000 ) E depois de um tempo você vendeu recebeu euma proposta e vendeu a lavanderia ( + 10.000).")
    else:
        dinheiro -= 500
        dinheiro += 10500
        felicidade -= 5
        dinheiro += 10000
        print("\n Os clientes continuaram insatisfeitos com a demora, mas o lucro continuou ( + 10.500) E depois de um tempo você vendeu recebeu euma proposta e vendeu a lavanderia ( + 10.000).")

#BOLSA DE VALORES
else:
    print("Você coloca seu dinheiro na bolsa ee começa a acompanhar as açoes")
    dinheiro -= 5000

    print("\n1º mês: ações caem 50% agora suas açoes valem (+2.500 e ")

    print("Deseja vender?")
    v1 = input("(s/n): ")

    if v1 == "s":
        print("(+2500 e -10 felicidade)")
        dinheiro += 2500
        felicidade -= 10
    else:
        print("\n2º mês: cai mais 50% agora suas açoes valem (+1750)")

        print("Deseja vender?")
        v2 = input("(s/n): ")

        if v2 == "s":
            print("(+1750 e -15 felicidade)")
            dinheiro += 1750
            felicidade -= 15
        else:
            print("\n3º mês: ações sobem 1400%! agora suas açoes valem (24500)")

            print("Deseja vender?")
            v3 = input("(s/n): ")

            if v3 == "s":
                print("(+24500 e +20 felicidade)")
                dinheiro += 24500
                felicidade += 20
            else:
                print("\n4º mês: o mercado quebra, você perde tudo.(-35 felicidade)")
                dinheiro += 0
                felicidade -= 35

#SEGUNDA ESCOLHA

print("\nApós seu ultimo investimento, você decide continuar... e decidir oque vai querer fazer:")
print("1 - Viajar para relaxar (-5000)")
print("2 - Abrir outro negócio (-7000)")
print("3 - Sair com amigos (-2000)")
sec = input("Escolha (1/2/3): ")

if sec == "1":
    dinheiro -= 5000
    felicidade += 30
    print("\nVocê reencontra seu crush do passado.")
    print("1 - Prometer mais tempo a ele(a)")
    print("2 - Dizer que o trabalho é prioridade")
    s2 = input("Escolha (1/2): ")

    if s2 == "1":
        print("Ele(a) fica muito feliz e vcs tem uma viagem incrivel (+20 felicidade)")
        felicidade += 20
    else:
        print("Você recebe novas oportunidades ( + 15.000 ) porem fica meio triste por não aproveitar ( - 5 felicidade )")
        felicidade -= 5
        dinheiro += 15000

elif sec == "2":
    print("Você abre um estudio de tecnologia")
    dinheiro -= 7000
    if felicidade >= 30:
        print("você alavanca seu estudio e as coisas dão certo ( +25.000 ) porém está cansado ( - 20 felicidade ) ")
        dinheiro += 25000
        felicidade -= 20
    else:
        print("você está meio deprimido mas tenta aguentar firme ( +12.000 ) e ( - 5 felicidade )")
        dinheiro += 12000
        felicidade -= 5

else:
    dinheiro -= 2000
    felicidade += 10
    print("\nSeus amigos chamam para viagens. ( +10 felicidade )")
    print("1 - Aceitar mais viagens (-1.500)")
    print("2 - Recusar e focar no trabalho")
    s3 = input("Escolha (1/2): ")

    if s3 == "1":
        print("Você se divertiu ( +25 felicidade )")
        dinheiro -= 1500
        felicidade += 25
    else:
        print("Você recebeu boas ofertas e ganhou ( +20.000 ) mas está cansado ( -15 felicidade ) ")
        dinheiro += 20000
        felicidade -= 15

#NOVA ROTINA

print("\nApós fazer suas escolhas você deve seguir a vida, qual caminho seguir adiante?:")
print("1 - Focar no trabalho")
print("2 - Focar nos relacionamentos ")
print("3 - Focar no equilíbrio")
rt = input("Escolha (1/2/3): ")

if rt == "1":
    print("Você se esforça muito, mas vê o resultado de suas açoes ( +50.000 e -30 felicidade) ")
    dinheiro += 50000
    felicidade -= 30
elif rt == "2":
    print("Você da um tempo do trabalho mas se sente muito feliz (+40 felcidade) ")
    felicidade += 40
else:
    print("Você consegue equilibrar o trtabalho e seus lazeres ( +20.000 e +15 felcidade)")
    dinheiro += 20000
    felicidade += 15

#ÚLTIMA ESCOLHA

print("\nVocê está seguindo bem a vida, tomando suas decisoes a agora vai ser a mais dificil delas, chegam mais propostas e eescolhas, oque vai ser?:")
print("1 - Proposta de expansão internacional")
print("2 - Priorizar a vida pessoal")
print("3 - Caminho do equilíbrio total")
ult = input("Escolha (1/2/3): ")

if ult == "1":
    print("Vai ser necessario muito esforço, existem duas possibilidades...")
    print("\n1 - Expandir TOTALMENTE")
    print("2 - Expandir PARCIALMENTE")
    u1 = input("Escolha (1/2): ")

    if u1 == "1":
        print("sua vida é seu trabalho... você ganha muito direito mas o estresse e a tristeza vem junto ( +80.000 e -40 felcidade ) ")
        dinheiro += 80000
        felicidade -= 40
    else:
        print("Você trabalha bastante e vê o lucro chegando ( +40.000 e -20 felicidade )")
        dinheiro += 40000
        felicidade -= 20

elif ult == "2":
    print("\nSeu(a) crush te chama para morar com ele(a) ")
    print("1 - Aceitar ")
    print("2 - Recusar ")
    u2 = input("Escolha (1/2): ")

    if u2 == "1":
        print("Você gasta dinheiro com a reforma, mas está MUITO feliz ( -10.000 e + 50 felicidade )")
        dinheiro -= 10000
        felicidade += 50
    else:
        print("Você recebe novas oportunidades de trabalho mas seu(a) crush fica triste ( +30.000 e -25 felicidade )")
        dinheiro += 30000
        felicidade -= 25

else:
    print("você teve duas novas ideias:")
    print("\n1 - Mentorar novos empreendedores")
    print("2 - Criar empresa com funcionários")
    u3 = input("Escolha (1/2): ")

    if u3 == "1":
        print("você está feliz e sua empresa deu um bom lucro ( +25000 e +25 felicidade )")
        dinheiro += 25000
        felicidade += 25
    else:
        print("Você esta bem feliz e dando um lucro ( +15000 e +40 felicidade )")
        dinheiro += 15000
        felicidade += 40


#RESULTADO FINAL

print("\n" + "="*30)
print("      RESULTADO DA JORNADA")
print("="*30)
print(f"Patrimônio Final: R$ {dinheiro}")
print(f"Nível de Felicidade: {felicidade} pts")
print("-"*30)

# Final 1: O Lobo de Wall Street
if dinheiro >= 150000 and felicidade <= 0:
    print(" FINAL: O LOBO DE WALL STREET")
    print("Você construiu um império colossal! Seu nome está no topo dos prédios.")
    print("Por outro lado, você não lembra a última vez que tirou férias ou sorriu.")
    print("O topo é lucrativo, mas muito solitário.")

# Final 2: O Equilíbrio de Ouro
elif dinheiro >= 100000 and felicidade >= 70:
    print(" FINAL: O EMPREENDEDOR CONSCIENTE")
    print("Você conseguiu o que poucos alcançam: ficou rico sem perder a alma.")
    print("Sua empresa é um sucesso e sua vida pessoal é vibrante.")
    print("Você é a prova de que dá para ter tudo com as escolhas certas.")

# Final 3: O Mochileiro da Galáxia
elif felicidade >= 150:
    print(" FINAL: O MOCHILEIRO DA FELICIDADE")
    print("Seu saldo bancário é modesto, mas seu coração transborda.")
    print("Você priorizou pessoas, viagens e momentos. Hoje vive uma vida")
    print("leve e cheia de histórias para contar. Dinheiro não te faz falta.")

# Final 4: Sobrevivente do Mercado
elif dinheiro > 30000 and felicidade >= 20:
    print(" FINAL: O SOBREVIVENTE")
    print("Você não ficou milionário nem virou um monge zen.")
    print("Lidera uma vida estável de classe média, com alguns luxos e")
    print("alguns estresses. É o caminho seguro que a maioria escolhe.")

# Final 5: O Burnout Crítico
elif felicidade <= -10:
    print(" FINAL: COLAPSO TOTAL")
    print("Você foi longe demais. O dinheiro acumulado agora serve apenas")
    print("para pagar as contas da terapia. O estresse venceu.")
    print("Talvez seja hora de vender tudo e começar do zero em uma praia.")

# Final 6: Recomeço Estratégico
else:
    print(" FINAL: O RECOMEÇO")
    print("As coisas não saíram como planejado, mas você ainda está de pé.")
    print("O mercado te ensinou lições valiosas. O próximo negócio será melhor.")

print("="*40)