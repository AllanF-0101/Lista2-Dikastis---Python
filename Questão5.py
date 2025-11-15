bolinhas_andre = int(input())
bolinhas_bruno = int(input())
bolinhas_clara = int(input())

resultado_rodada = ""

erros_andre = 0
andre_em_jogo = True

erros_bruno = 0
bruno_em_jogo = True

erros_clara = 0
clara_em_jogo = True

jogadores_ativos = 3
turno_jogador = 1

ganhador = ""

while jogadores_ativos > 1:
    
    if turno_jogador == 1 and not andre_em_jogo:
        turno_jogador = 2
    if turno_jogador == 2 and not bruno_em_jogo:
        turno_jogador = 3
    if turno_jogador == 3 and not clara_em_jogo:
        turno_jogador = 1
    if turno_jogador == 1 and not andre_em_jogo:
        turno_jogador = 2

    if turno_jogador == 1:
        resultado_rodada = input().lower()
        if resultado_rodada == "acertou":
            erros_andre = 0
            if bruno_em_jogo and clara_em_jogo:
                bolinhas_andre += 2
                bolinhas_bruno -= 1
                bolinhas_clara -= 1
            elif bruno_em_jogo:
                bolinhas_andre += 1
                bolinhas_bruno -= 1
            elif clara_em_jogo:
                bolinhas_clara -= 1
                bolinhas_andre += 1

            if bolinhas_bruno < 0:
                bolinhas_bruno = 0
            if bolinhas_clara < 0:
                bolinhas_clara = 0

            if bolinhas_bruno == 0 and bruno_em_jogo:
                print("bruno saiu do jogo")
                bruno_em_jogo = False
                jogadores_ativos -= 1
                if clara_em_jogo:
                    turno_jogador = 3

            if bolinhas_clara == 0 and clara_em_jogo:
                print("clara saiu do jogo")
                clara_em_jogo = False
                jogadores_ativos -= 1
                
        elif resultado_rodada == "errou":
            erros_andre += 1
            if erros_andre == 3:
                andre_em_jogo = False
                jogadores_ativos -= 1
                print("andre perdeu feio")
        resultado_rodada = ""

    if turno_jogador == 2 and bruno_em_jogo:
        resultado_rodada = input().lower()
        if resultado_rodada == "acertou":
            erros_bruno = 0
            if andre_em_jogo and clara_em_jogo:
                bolinhas_bruno += 2
                bolinhas_andre -= 1
                bolinhas_clara -= 1
            elif andre_em_jogo:
                bolinhas_bruno += 1
                bolinhas_andre -= 1
            elif clara_em_jogo:
                bolinhas_clara -= 1
                bolinhas_bruno += 1

            if bolinhas_andre < 0:
                bolinhas_andre = 0
            if bolinhas_clara < 0:
                bolinhas_clara = 0

            if bolinhas_andre == 0 and andre_em_jogo:
                print("andre saiu do jogo")
                andre_em_jogo = False
                jogadores_ativos -= 1
                if clara_em_jogo:
                    turno_jogador = 3

            if bolinhas_clara == 0 and clara_em_jogo:
                print("clara saiu do jogo")
                clara_em_jogo = False
                jogadores_ativos -= 1
                
        elif resultado_rodada == "errou":
            erros_bruno += 1
            if erros_bruno == 3:
                bruno_em_jogo = False
                jogadores_ativos -= 1
                print("bruno perdeu feio")
        resultado_rodada = ""

    if turno_jogador == 3 and clara_em_jogo:
        resultado_rodada = input().lower()
        if resultado_rodada == "acertou":
            erros_clara = 0
            if bruno_em_jogo and andre_em_jogo:
                bolinhas_clara += 2
                bolinhas_bruno -= 1
                bolinhas_andre -= 1
            elif bruno_em_jogo:
                bolinhas_clara += 1
                bolinhas_bruno -= 1
            elif clara_em_jogo:
                bolinhas_andre -= 1
                bolinhas_clara += 1

            if bolinhas_bruno < 0:
                bolinhas_bruno = 0
            if bolinhas_andre < 0:
                bolinhas_andre = 0

            if bolinhas_andre == 0 and andre_em_jogo:
                print("andre saiu do jogo")
                andre_em_jogo = False
                jogadores_ativos -= 1
                if clara_em_jogo:
                    turno_jogador = 3

            if bolinhas_bruno == 0 and bruno_em_jogo:
                print("bruno saiu do jogo")
                bruno_em_jogo = False
                jogadores_ativos -= 1
                
        elif resultado_rodada == "errou":
            erros_clara += 1
            if erros_clara == 3:
                clara_em_jogo = False
                jogadores_ativos -= 1
                print("clara perdeu feio")
        resultado_rodada = ""
        
    if turno_jogador == 1:
        turno_jogador = 2
    elif turno_jogador == 2:
        turno_jogador = 3
    elif turno_jogador == 3:
        turno_jogador = 1

if andre_em_jogo and not bruno_em_jogo and not clara_em_jogo:
    ganhador = 'andre'
elif bruno_em_jogo and not andre_em_jogo and not clara_em_jogo:
    ganhador = 'bruno'
else:
    ganhador = 'clara'

print(f"{ganhador} ganhou")
print("a quantidade final de bolas foi:")
print(f"andre: {bolinhas_andre}")
print(f"bruno: {bolinhas_bruno}")
print(f"clara: {bolinhas_clara}")