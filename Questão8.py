print("Serão 12 desenvolvedores defendendo a honra de seus lados do código! Que vença a melhor stack!")
time_atacante = str(input())
area_morto_front = 0 #Front_End
quantidade_jogadores_front = 6

area_morto_back = 0 #Back_End
quantidade_jogadores_back = 6

jogador_morto_front = False
jogador_morto_back = False

time_vencedor = ""

while time_atacante != "Front-End" and time_atacante != "Back-End":
    print("Entrada inválida!")
    time_atacante = str(input())

while quantidade_jogadores_front > 0 and quantidade_jogadores_back > 0:
    if not jogador_morto_front and not jogador_morto_back:
        #Avaliação do Front-End
        if time_atacante == "Front-End":
            resultado_ataque = input()

            while resultado_ataque != "acertou" and resultado_ataque != "errou":
                print("Entrada inválida!")
                resultado_ataque = input()

            if resultado_ataque == "acertou":
                print(f"{time_atacante} acertou um jogador!")
                quantidade_jogadores_back -= 1
                area_morto_back += 1
                jogador_morto_back = True
                print(f"Back-End: {quantidade_jogadores_back} dev(s) em campo. | Front-End: {quantidade_jogadores_front} dev(s) em campo.")
                
            elif resultado_ataque == "errou":
                if area_morto_front > 0:
                    resultado_defesa = input()

                    while resultado_defesa != "pegou" and resultado_defesa != "deixou":
                        print("Entrada inválida!")
                        resultado_defesa = input()

                    if resultado_defesa == "pegou":
                        time_atacante = "Back-End"
                    elif resultado_defesa == "deixou":
                        jogador_morto_front = True
                else:
                    time_atacante = "Back-End"
        #Avaliação do Back-End
        elif time_atacante == "Back-End":
            resultado_ataque = input()

            while resultado_ataque != "acertou" and resultado_ataque != "errou":
                print("Entrada inválida!")
                resultado_ataque = input()

            if resultado_ataque == "acertou":
                print(f"{time_atacante} acertou um jogador!")
                quantidade_jogadores_front -= 1  
                area_morto_front += 1
                jogador_morto_front = True
                print(f"Back-End: {quantidade_jogadores_back} dev(s) em campo. | Front-End: {quantidade_jogadores_front} dev(s) em campo.")
                
            elif resultado_ataque == "errou":
                if area_morto_back > 0:
                    resultado_defesa = input()

                    while resultado_defesa != "pegou" and resultado_defesa != "deixou":
                        print("Entrada inválida!")
                        resultado_defesa = input()

                    if resultado_defesa == "pegou":
                        time_atacante = "Front-End"
                    elif resultado_defesa == "deixou":
                        jogador_morto_back = True
                else:
                    time_atacante = "Front-End"
    #Caso dos mortos
    else:
        #Morto do Front ataca
        if jogador_morto_front:
            resultado_ataque = input()

            while resultado_ataque != "acertou" and resultado_ataque != "errou":
                print("Entrada inválida!")
                resultado_ataque = input()

            if resultado_ataque == "acertou":
                print(f"O morto do Front-End acertou um jogador!")
                quantidade_jogadores_front += 1
                quantidade_jogadores_back -= 1
                area_morto_back += 1
                area_morto_front -= 1
                jogador_morto_front = False
                jogador_morto_back = True
                print(f"Back-End: {quantidade_jogadores_back} dev(s) em campo. | Front-End: {quantidade_jogadores_front} dev(s) em campo.")


            elif resultado_ataque == "errou":
                resultado_defesa = input()
                while resultado_defesa != "pegou" and resultado_defesa != "deixou":
                    print("Entrada inválida!")
                    resultado_defesa = input()
                if resultado_defesa == "pegou":
                    time_atacante = "Back-End"
                elif resultado_defesa == "deixou":
                    time_atacante = "Front-End"
                jogador_morto_front = False
        #Morto do Back ataca
        elif jogador_morto_back:
            resultado_ataque = input()

            while resultado_ataque != "acertou" and resultado_ataque != "errou":
                print("Entrada inválida!")
                resultado_ataque = input()

            if resultado_ataque == "acertou":
                print(f"O morto do Back-End acertou um jogador!")
                quantidade_jogadores_back += 1
                quantidade_jogadores_front -= 1
                area_morto_front += 1
                area_morto_back -= 1
                jogador_morto_back = False
                jogador_morto_front = True
                print(f"Back-End: {quantidade_jogadores_back} dev(s) em campo. | Front-End: {quantidade_jogadores_front} dev(s) em campo.")
                
            elif resultado_ataque == "errou":
                resultado_defesa = input()
                while resultado_defesa != "pegou" and resultado_defesa != "deixou":
                    print("Entrada inválida!")
                    resultado_defesa = input()
                if resultado_defesa == "pegou":
                    time_atacante = "Front-End"
                elif resultado_defesa == "deixou":
                    time_atacante = "Back-End"
                jogador_morto_back = False

if quantidade_jogadores_front > 0:
    time_vencedor = "Front-End"
    print(f"Vitória do Front-End! Restaram {quantidade_jogadores_front} devs ainda segurando o layout!")
else:
    time_vencedor = "Back-End"
    print(f"Vitória do Back-End! Restaram {quantidade_jogadores_back} devs ainda mantendo o servidor de pé!")

