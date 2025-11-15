qtd_partidas = int(input())
vitoria_arthur = False
vitoria_joao = False

print("Começa agora o treinamento para grande final mundial de cabo de guerra!")

while qtd_partidas % 2 == 0:
    print("Não deverá haver empates! O número de partidas deverá ser ímpar.")
    qtd_partidas = int(input())
print(f"Eles batalharão em {qtd_partidas} longas partidas.")
    

forca_arthur = int(input())
forca_joao = int(input())

resistencia_geral = int(input())
resistencia_arthur = resistencia_geral
resistencia_joao = resistencia_geral
pontos_arthur = 0
pontos_joao = 0
cont = 1

jogo_continua = True
while jogo_continua:
    vitoria_arthur = False

    print(f"Começa a {cont}ª partida!\nPlacar geral: {pontos_arthur} X {pontos_joao}")
    
    while resistencia_arthur > 0 and resistencia_joao > 0:
        quantidade_divisores = 0
        numero = int(input())
        for j in range(1, numero+1):
            if numero % j == 0:
                quantidade_divisores += 1
        if quantidade_divisores % 2 == 1 or numero == 0:
            print("O número é um quadrado perfeito! Arthur consegue puxar mais forte.")
            resistencia_arthur += 1
            resistencia_joao -= 1
        elif quantidade_divisores == 2:
            print("O primo do primo é primo do primo? João puxa mais forte!")
            resistencia_joao += 1
            resistencia_arthur -= 1
        else:
            if forca_arthur > forca_joao:
                mais_forte = "Arthur"
                mais_fraco = "João"
                resistencia_arthur += 1
                resistencia_joao -= 1
            else:
                mais_forte = "João"
                mais_fraco = "Arthur"
                resistencia_arthur -= 1
                resistencia_joao += 1
            print(f"{mais_forte} é o mais forte! {mais_fraco} não consegue segurar.")


    if resistencia_joao <= 0:
        print("Arthur dá orgulho para Maceió e ganha a partida!")
        pontos_arthur += 1
        
    else:
        print("João usa seus talentos de mangueboy e leva essa para casa!")
        pontos_joao += 1
    partidas_restantes = qtd_partidas - cont
    diferença_pontos = abs(pontos_arthur - pontos_joao)

    
    if (diferença_pontos > partidas_restantes) or (cont == qtd_partidas):
        jogo_continua = False
        
    cont += 1
        #Caso em que não há mais chance de virada            
        
    resistencia_arthur, resistencia_joao = resistencia_geral, resistencia_geral

print(f"\nAgora eles estão prontos para o mundial!\nPlacar final: {pontos_arthur} X {pontos_joao}")
ganhador = ""
perdedor = ""
if pontos_arthur > pontos_joao:
    ganhador = "Arthur"
    perdedor = "João"
else:
    ganhador = "João"
    perdedor = "Arthur"
if pontos_joao == 0:
    print("João não teve chance! Arthur venceu todas as partidas.")
elif pontos_arthur == 0:
    print("Arthur não teve chance! João venceu todas as partidas.")
else:
    diferença_final = abs(pontos_arthur - pontos_joao)
    print(f"O ganhador foi {ganhador} com uma diferença de {diferença_final} partidas.")