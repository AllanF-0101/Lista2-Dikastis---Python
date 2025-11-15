N = int(input())
print("Vai começar a brincadeira! Será que a palavra vai ficar igual até o fim?")
cont = 0
reference_word = ""
error_report = ""
error_cont = 0
participant_name = ""
talked_word = ""

first_name_error = ""
second_name_error = ""
first_word_error = ""

while(cont < N):
    participant_name = str(input())
    talked_word = str(input())
    
    if cont == 0:
        reference_word = talked_word
    else:
        if talked_word != previous_word:
            print(f"Parece que {participant_name} não conseguiu ouvir muito bem e acabou passando pra frente uma palavra diferente da que escutou…")
            error_cont+=1
            if error_cont == 1:
                first_name_error = participant_name
                first_word_error = talked_word
            if error_cont == 2:
                second_name_error = participant_name
            if error_cont == 5:
                print(f"Caramba, que confusão! A palavra {reference_word} já tá toda embaralhada e virou {talked_word}!")
    previous_word = talked_word
    cont+=1

if error_cont > 0:
    if talked_word == reference_word:
        print(f"Parece que ocorreram {error_cont} trocas durante o processo, mas mesmo com essa pequena confusão, a palavra {reference_word} conseguiu chegar no fim do telefone sem fio.")
    else:
        if error_cont == 1:
            print(f"Poxa, foi por pouco, só quem errou foi {first_name_error} que disse {first_word_error} ao invés de {reference_word}…")
        elif error_cont == 2:
            print(f"Se não fosse pelos erros de {first_name_error} e {second_name_error} a palavra {reference_word} poderia ter chegado até o fim, talvez eles devessem tentar de novo.")
        else:
            print(f"É, parece que os alunos se confundiram bastante durante a brincadeira e a palavra {reference_word} acabou virando {talked_word}. No total, ocorreram {error_cont} trocas.")
else:
    print(f"Impressionante, todos os jogadores ouviram e falaram perfeitamente a palavra {reference_word}! Talvez os telefones modernos comecem a perder espaço pra moda antiga.")
    