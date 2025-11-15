name1, name2, name3 = str(input()), str(input()), str(input())
cont1, cont2, cont3 = 0, 0, 0
var = True

print("Vai começar o esconde-esconde UFPE 2025!\n")
print(f"Prontos ou não, lá vai {name1}.")

#Loop do primeiro nome

#CFCH
print(f"Agora {name1} procurará no CFCH.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont1 += 1
        print(f"{name1} achou uma pessoa!")
    Input = input()

#CTG
print(f"Agora {name1} procurará no CTG.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont1 += 1
        print(f"{name1} achou uma pessoa!")
    Input = input()

#CIN
print(f"Agora {name1} procurará no CIN.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont1 += 1
        print(f"{name1} achou uma pessoa!")
    Input = input()

print(f"\nProntos ou não, lá vai {name2}.")
#Loop do segundo nome
#CFCH
print(f"Agora {name2} procurará no CFCH.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont2 += 1
        print(f"{name2} achou uma pessoa!")
    Input = input()

#CTG
print(f"Agora {name2} procurará no CTG.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont2 += 1
        print(f"{name2} achou uma pessoa!")
    Input = input()

#CIN
print(f"Agora {name2} procurará no CIN.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont2 += 1
        print(f"{name2} achou uma pessoa!")
    Input = input()

print(f"\nProntos ou não, lá vai {name3}.")
#Loop do terceiro nome
#CFCH
print(f"Agora {name3} procurará no CFCH.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont3 += 1
        print(f"{name3} achou uma pessoa!")
    Input = input()

#CTG
print(f"Agora {name3} procurará no CTG.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont3 += 1
        print(f"{name3} achou uma pessoa!")
    Input = input()

#CIN
print(f"Agora {name3} procurará no CIN.")
Input = input()
while Input != "Fim da busca nesse prédio.":
    if Input == "Achou uma pessoa!":
        cont3 += 1
        print(f"{name3} achou uma pessoa!")
    Input = input()

pontuacao_total = cont1 + cont2 + cont3

if pontuacao_total == 0:
    print("\nNinguém foi encontrado, nenhum dos buscadores ganhou a disputa.")
elif cont1 > cont2 and cont1 > cont3:
    print(f"\n{name1} é o(a) melhor no esconde-esconde da UFPE!")
elif cont2 > cont1 and cont2 > cont3:
    print(f"\n{name2} é o(a) melhor no esconde-esconde da UFPE!")
else:
    print(f"\n{name3} é o(a) melhor no esconde-esconde da UFPE!")

# for i in range(0, 3):
#     print(f"Agora {name} procurará no CFCH.")
#     Input = input()
#     while Input != "Fim da busca nesse prédio.":
#         if Input == "Achou uma pessoa! ":
#             cont1 += 1
#             print(f"{name1} achou uma pessoa!")
#         Input = ""

#     #CTG
#     print(f"Agora {name1} procurará no CTG.")
#     Input = input()
#     while Input != "Fim da busca nesse prédio.":
#         if Input == "Achou uma pessoa! ":
#             cont1 += 1
#             print(f"{name1} achou uma pessoa!")
#         Input = ""

#     #CIN
#     print(f"Agora {name1} procurará no CIN.")
#     Input = input()
#     while Input != "Fim da busca nesse prédio.":
#         if Input == "Achou uma pessoa! ":
#             cont1 += 1
#             print(f"{name1} achou uma pessoa!")
#         Input = ""