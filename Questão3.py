candies = int(input())
Player1 = str(input()).capitalize()
Player2 = str(input()).capitalize()
Players = Player1 + Player2
life1 = 10
life2 = 10
champion = ""

rounds_quantities1 = candies // 10
rounds_quantities2 = candies % 10
total_rounds = 0

if rounds_quantities2 > 0:
    total_rounds = rounds_quantities1 + 1
else:
    total_rounds = rounds_quantities1

if "Arthur" not in Players:
    print("Epa!!! E cadê o dono dos doces??")
else:
    print("A batalha vai começar!")
    for i in range(total_rounds):
        life1 = 10
        life2 = 10
        if i == 0 and candies % 10 != 0:
            print(f"Pra aquecer, essa primeira vale menos, só {rounds_quantities2} doces!")
        else:
            print(f"Batalha número {i+1}!")
        while life1 > 0 and life2 > 0:
            jogada1 = str(input()).lower()
            jogada2 = str(input()).lower()
            if jogada1 == "papel" and jogada2 == "tesoura":
                life1 = life1 - 3
                life2 = life2 + 1
                if life1 < 0:
                    life1 = 0
                if life2 < 0:
                    life2 = 0
                print(f"Esse turno terminou com {Player1} tendo {life1} de vida e {Player2} tendo {life2}!")
            elif jogada2 == "papel" and jogada1 == "tesoura":
                life2 = life2 - 3
                life1 = life1 + 1
                if life1 < 0:
                    life1 = 0
                if life2 < 0:
                    life2 = 0
                print(f"Esse turno terminou com {Player1} tendo {life1} de vida e {Player2} tendo {life2}!")
            elif jogada1 == "pedra" and jogada2 == "papel":
                life1 = life1 - 2
                life2 = life2 + 2
                if life1 < 0:
                    life1 = 0
                if life2 < 0:
                    life2 = 0
                print(f"Esse turno terminou com {Player1} tendo {life1} de vida e {Player2} tendo {life2}!")
            elif jogada2 == "pedra" and jogada1 == "papel":
                life2 = life2 - 2
                life1 = life1 + 2
                if life1 < 0:
                    life1 = 0
                if life2 < 0:
                    life2 = 0
                print(f"Esse turno terminou com {Player1} tendo {life1} de vida e {Player2} tendo {life2}!")
            elif jogada1 == "pedra" and jogada2 == "tesoura":
                life2 = life2 - 4
                if life1 < 0:
                    life1 = 0
                if life2 < 0:
                    life2 = 0
                print(f"Esse turno terminou com {Player1} tendo {life1} de vida e {Player2} tendo {life2}!")
            elif jogada2 == "pedra" and jogada1 == "tesoura":
                life1 = life1 - 4
                if life1 < 0:
                    life1 = 0
                if life2 < 0:
                    life2 = 0
                print(f"Esse turno terminou com {Player1} tendo {life1} de vida e {Player2} tendo {life2}!")
            else:
                print("Eita, jogaram a mesma coisa dessa vez.")
        
        if life1 == 0:
            champion = Player2
        elif life2 == 0:
            champion = Player1
        print(f"A rodada {i+1} vai para {champion}, que garante seus doces!")