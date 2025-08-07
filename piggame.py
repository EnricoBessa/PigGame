import random

def roll(): 
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)

    return roll

while True:
    players = input("Insira o numero de jogadores (2 - 4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= players:
            break
        else:
            print("Tem que ter de 2 a 4 jogadores")
    else:
        print("Invalido")    

max_score = 50
player_scores = [0 for i in range(players)]        

while max(player_scores) < max_score:
    print("\n")
    for player_index in range(players):
        print("=========== Jogador ", player_index + 1, " sua vez chegou ===========")
        print("Seu score é de ", player_scores[player_index])
        current_score = 0

        while True: 
            should_roll = input("Voce gostaria de rodar o dado? s/n")
            if should_roll.lower() != "s":
                break
            value = roll()     
            if value == 0:
                print("Voce rodou o dado e caiu 1. PARABENS!")   
                current_score = 0
                break
            else:
                current_score += value
                print("Voce rodou o dado e caiu ", value, ". Tente novamente")   

            print("O seu score é ", current_score)
        
        player_scores[player_index] =+ current_score
        print("Seu score total é de ", player_scores[player_index])

max_score = max(player_scores)
winnin_index = player_scores.index(max_score)
print("Jogador com o maior score foi o ", winnin_index + 1, " com o score de um total de ", max_score)