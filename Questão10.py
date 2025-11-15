print("Que comece o jogo! Adivinhe a palavra, mas cuidado para não cair na armadilha.")
numero_rodadas = int(input())
chute = ""

for i in range(1, numero_rodadas + 1):
    print(f"Rodada {i}/{numero_rodadas}:")
    palavra_secreta = input().lower()

    palavra_secreta_sem_repeticao = ''
    palavra_fantasma_sem_repeticao = ''
    letras_tentadas = ""
    letras_tentadas_sem_repeticao =""
    cont = 0
    aux1 = ''
    test = True

    #Tirar as letras repetidas da palavra secreta
    for letra in palavra_secreta:
        if letra not in aux1: aux1 += letra
    palavra_secreta_sem_repeticao = aux1

    while test:
        cont = 0
        aux2 = ''
        palavra_fantasma = input().lower()

        #Tirar as letras repetidas da palavra fantasma
        for letra in palavra_fantasma:
            if letra not in aux2: aux2 += letra
        palavra_fantasma_sem_repeticao = aux2
        #Comparação das letras de cada palavra
        for letra in palavra_fantasma_sem_repeticao:
            if letra in palavra_secreta_sem_repeticao:
                cont += 1
        
        if cont >= 3:
            print(f"A palavra fantasma possui {cont} letras presentes na palavra secreta. Tente uma com menos de 3 letras iguais.")
            palavra_fantasma = ""
        else:
            test = False

    #Início do jogo
    tentativas = 0
    vidas = 6
    letras_corretas = ''

    print("Palavra: ", end="")
    palavra_mostrada = ""
    for j in range(1, len(palavra_secreta) + 1):
        if j == len(palavra_secreta):
            palavra_mostrada += "_"
        else:
            palavra_mostrada += "_ "

    print(palavra_mostrada)

    while vidas > 0 and len(letras_corretas) < len(palavra_secreta_sem_repeticao):
        chute = input().lower()
        if chute in letras_tentadas:
            print(f"Você já tentou a letra '{chute}'. Tente outra.")
        else:
            tentativas += 1
            achou = False

            if chute in palavra_secreta:
                print(f"Boa! A letra '{chute}' está na palavra.")
                letras_corretas += chute
            elif chute not in palavra_secreta and chute not in palavra_fantasma:
                print(f"Naao! A letra '{chute}' não está na palavra. Você perdeu 1 vida.")
                vidas -= 1
            elif chute not in palavra_secreta and chute in palavra_fantasma:
                print(f"CUIDADO! A letra '{chute}' é uma armadilha! Você perdeu 2 vidas.")
                vidas -= 2
                if vidas < 0:
                    vidas = 0

            if letras_tentadas_sem_repeticao == "":
                letras_tentadas_sem_repeticao = chute
            else:
                letras_tentadas_sem_repeticao += ", " + chute
            
            palavra_mostrada = ""
            contador = 1
            for letra in palavra_secreta:
                letra_encontrada = False
                for letra_correta in letras_corretas:
                    if letra_correta == letra:
                        letra_encontrada = True
                if letra_encontrada:
                    palavra_mostrada += letra
                else:
                    palavra_mostrada += "_"
                if contador < len(palavra_secreta):
                    palavra_mostrada += " "
                contador += 1
            letras_tentadas += chute

            ganhou = False
            if len(letras_corretas) == len(palavra_secreta_sem_repeticao):
                ganhou = True
            if vidas > 0:
                if len(letras_corretas) < len(palavra_secreta_sem_repeticao):
                    print("=====================")
                    print("Palavra: " + palavra_mostrada)
                    print(f"Vidas restantes: {vidas}")
                    print(f"Letras chutadas: {letras_tentadas_sem_repeticao}")
                    print("=====================")
            if ganhou:
                print(f"Parabéns, Adivinho! Você descobriu a palavra secreta: {palavra_secreta.capitalize()}.\nTotal de tentativas: {tentativas}")
            if vidas <= 0:
                print(f"Fim de jogo! A forca está completa e o Adivinho perdeu. A palavra secreta era: {palavra_secreta.capitalize()}.")