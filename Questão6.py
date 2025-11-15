n = int(input())

quantidade_tentativas1 = 0
quantidade_tentativas2 = 0
quantidade_tentativas3 = 0
quantidade_tentativas4 = 0

maior_casa1 = 0
maior_casa2 = 0
maior_casa3 = 0
maior_casa4 = 0

ana_completou = False
adrieli_completou = False
joab_completou = False
duda_completou = False
quantidade_vencedores = 0

vencedores = ""

for i in range(4):
    if i == 0:
        for j in range(n):
            tentativa = int(input())
            maior_casa1 = tentativa
            quantidade_tentativas1 += 1
            if quantidade_tentativas1 == n:
                print(f"Ana tentou {quantidade_tentativas1} vezes e completou a última casa {maior_casa1}")
                if tentativa == 5:
                    ana_completou = True
                    print(f"Ana completou a amarelinha!")
                    quantidade_vencedores +=1
                    vencedores = "Ana"
                else:
                    print(f"Ana não conseguiu completar a amarelinha!")
    tentativa = 0

    if i == 1:
        for j in range(n):
            tentativa = int(input())
            maior_casa2 = tentativa
            quantidade_tentativas2 += 1
            if quantidade_tentativas2 == n:
                print(f"Adrieli tentou {quantidade_tentativas2} vezes e completou a última casa {maior_casa2}")
                if tentativa == 5:
                    adrieli_completou = True
                    print(f"Adrieli completou a amarelinha!")
                    quantidade_vencedores +=1
                    if vencedores == "":
                        vencedores = "Adrieli"
                    else:
                        vencedores = vencedores + ", Adrieli"
                else:
                    print(f"Adrieli não conseguiu completar a amarelinha!")
    tentativa = 0

    if i == 2:
        for j in range(n):
            tentativa = int(input())
            maior_casa3 = tentativa
            quantidade_tentativas3 += 1
            if quantidade_tentativas3 == n:
                print(f"Joab tentou {quantidade_tentativas3} vezes e completou a última casa {maior_casa3}")
                if tentativa == 5:
                    joab_completou = True
                    print(f"Joab completou a amarelinha!")
                    quantidade_vencedores+=1
                    if vencedores == "":
                        vencedores = "Joab"
                    else:
                        vencedores = vencedores + ", Joab"
                else:
                    print(f"Joab não conseguiu completar a amarelinha!")
    tentativa = 0

    if i == 3:
        for j in range(n):
            tentativa = int(input())
            maior_casa4 = tentativa
            quantidade_tentativas4 += 1
            if quantidade_tentativas4 == n:
                print(f"Duda tentou {quantidade_tentativas4} vezes e completou a última casa {maior_casa4}")
                if tentativa == 5:
                    duda_completou = True
                    print(f"Duda completou a amarelinha!")
                    quantidade_vencedores+=1
                    if vencedores == "":
                        vencedores = "Duda"
                    else:
                        vencedores = vencedores + ", Duda"
                else:
                    print(f"Duda não conseguiu completar a amarelinha!")

if quantidade_vencedores == 1:
    if ana_completou:
        print(f"O vencedor é Ana!")
    if adrieli_completou:
        print(f"O vencedor é Adrieli!")
    if joab_completou:
        print(f"O vencedor é Joab!")
    if duda_completou:
        print(f"O vencedor é Duda!")
if quantidade_vencedores > 1:
    print(f"Houve empate entre: {vencedores}")
    