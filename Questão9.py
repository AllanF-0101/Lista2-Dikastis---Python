print("INICIANDO SIMULAÇÃO...")
jogador1 = input()
while jogador1 != "Arthur" and jogador1 != "Samuel":
    print("Jogador inválido! Essa competição é apenas entre Arthur e Samuel!")
    jogador1 = input()

print(f"{jogador1} começa na corda!")

if jogador1 == "Arthur":
    jogador2 = "Samuel" 
elif jogador1 == "Samuel":
    jogador2 = "Arthur"

ganhador = ""
ritmo = 0
aposta = 0
quantidade_tropeços = 0

qtd_rodadas = int(input())

contador = 1
pontosarthur = 0
pontossamuel = 0
        
while contador <= qtd_rodadas:
    tropecou = False
    quantidade_tropeços = 0
    mensagem_anterior = False
    print(f"Começa a {contador}ª rodada!")
    if contador == qtd_rodadas:
        print("Última rodada! Valendo 2 pontos!")
    
    ritmo = int(input())
    aposta = int(input())

    print(f"{jogador2} aposta que {jogador1} não chega a {aposta} pulos! Vamos ver se é verdade! O ritmo de {jogador1} será {ritmo}!")

    quadrado_perfeito = False
    primeira_avaliaçao = False
    segunda_avaliacao = False
    ultima_rodada = False

    pulos_restantes = aposta

    while pulos_restantes > 0 and quantidade_tropeços < 3:
        soma = 0
        for i in str(pulos_restantes):
            soma += int(i)

        quantidade_divisores1 = 0
        quantidade_divisores2 = 0

        eq1 = 5*(soma**2) + 4
        eq2 = 5*(soma**2) - 4

        #Avalia, para a primeira equação, se o número é quadrado perfeito
        for k in range(1, eq1 + 1):
            if eq1 % k == 0:
                quantidade_divisores1 += 1

        #Avalia, para a segunda equação, se o número é quadrado perfeito
        for k in range(1, eq2 + 1):
            if eq2 % k == 0:
                quantidade_divisores2 += 1
        
        quadrado_perfeito = (quantidade_divisores1 % 2 == 1) or (quantidade_divisores2 % 2 == 1)

        if quadrado_perfeito:
            print(f"O número da soma é {soma}, que faz parte da sequência de Fibonacci!! {jogador1} tropeça!")
            quantidade_tropeços += 1

            if quantidade_tropeços == 3:
                print(f"E agora não tem jeito, {jogador1} cai de cara no chão!")
                tropecou = True
        else:
            if pulos_restantes >= aposta/4 or mensagem_anterior:
                print(f"{jogador1} pula com maestria! Faltam {pulos_restantes} pulos!")
            if pulos_restantes < aposta / 4 and not mensagem_anterior:
                print(f"{jogador1} está quase chegando ao apostado! Falta pouco!")
                mensagem_anterior = True
            
        
        pulos_restantes -= ritmo

    if pulos_restantes > aposta / 2:
        print(f"Nossa!! Parece que {jogador1} não chegou nem na metade do apostado! Ainda bem que não foi competir pra valer no Round 6!")
    elif aposta / 2 >= pulos_restantes and pulos_restantes >= aposta * (1/4):
        print(f"Nem muito perto, nem muito longe do apostado. Talvez {jogador1} teve apenas azar!")
    elif pulos_restantes < aposta * (1/4) and pulos_restantes > 0:
        print(f"Quase lá! por pouco {jogador1} não alcançou o apostado!")
    elif pulos_restantes == 0 and not tropecou:
        print(f"{jogador1} cumpriu o prometido e alcançou {aposta} pulos! Ponto merecidíssimo!")
    
    diferença = abs(pulos_restantes)

    if pulos_restantes < 0:
        print(f"{jogador1} vai além, e supera a aposta em {diferença} Ponto(s)! Deixou o {jogador2} no chinelo!")
    
    if contador == qtd_rodadas:
        ultima_rodada = True
    if pulos_restantes <= 0 and not ultima_rodada and not tropecou:
        if jogador1 == "Arthur":
            pontosarthur += 1
        else:
            pontossamuel += 1
    elif pulos_restantes <= 0 and ultima_rodada and not tropecou:
        if jogador1 == "Arthur":
            pontosarthur += 2
        else:
            pontossamuel += 2
    
    if jogador1 == "Arthur":
        jogador1 = "Samuel"
        jogador2 = "Arthur"
    elif jogador1 == "Samuel":
        jogador1 = "Arthur"
        jogador2 = "Samuel"
    
    contador+=1

if pontosarthur > pontossamuel:
    ganhador = "Arthur"
elif pontossamuel > pontosarthur:
    ganhador = "Samuel"

print("COMPUTANDO PREVISÃO FINAL...")
if ganhador == "Arthur":
    print(f"Arthur venceu a competição com {pontosarthur} ponto(s)! Trouxe orgulho para Maceió!")
elif ganhador == "Samuel":
    print(f"Samuel venceu a competição com {pontossamuel} ponto(s)! O Messi careca em sua foto de perfil ficaria impressionado se soubesse!")

if pontosarthur > 0 and pontossamuel > 0 and pontosarthur == pontossamuel:
    print(f"Houve um empate técnico! Ambos fizeram {pontosarthur} ponto(s)! Óbvio que os dois monitores mais rápidos iriam empatar!")

if pontosarthur == 0 and pontossamuel == 0:
    print("Ninguém pontuou! Que competição sem graça! Acho que os monitores se garantem mais nas dúvidas de IP mesmo...")
