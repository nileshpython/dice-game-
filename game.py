import random


player1_history = []
player1_position_history = []
player2_history = []
player2_position_history = []
player3_history = []
player3_position_history = []
player4_history = []
player4_position_history = []


def getdice():
    d = random.randint(1,6)
    print('dice number:', d)
    return d


def player1(dice):
    if len(player1_position_history)>=1 and player1_position_history[-1]+dice== 16:
        print("player 1 win")

    if len(player1_position_history)>=1 and player1_position_history[-1] and player1_position_history[-1]+dice <=16:
        player1_position_history.append(player1_position_history[-1]+dice)
    else:
        player1_position_history.append(dice)
    player1_history.append(dice)

    print("#########player 1#########")
    print("dice history : ", player1_history)
    print("posion history : ", player1_position_history)

def player2(dice):
    if len(player2_position_history)>=1 and player2_position_history[-1]+dice== 16:
        print("player 2 win")

    if len(player2_position_history)>=1 and player2_position_history[-1] and player2_position_history[-1]+dice <=16:
        player2_position_history.append(player2_position_history[-1]+dice)
    else:
        player2_position_history.append(dice)
    player2_history.append(dice)
   
    print("########player 2######")
    print("dice history : ", player2_history)
    print("posion history : ", player2_position_history)

def player3(dice):
    if len(player3_position_history)>=1 and player3_position_history[-1]+dice== 16:
        print("player 3 win")

    if len(player3_position_history)>=1 and player3_position_history[-1] and player3_position_history[-1]+dice <=16:
        player3_position_history.append(player3_position_history[-1]+dice)
    else:
        player3_position_history.append(dice)
    player3_history.append(dice)

    print("#########player 3######")
    print("dice history : ", player3_history)
    print("posion history : ", player3_position_history)

def player4(dice):
    if len(player4_position_history)>=1 and player4_position_history[-1]+dice== 16:
        print("player 4 win")

    if len(player4_position_history)>=1 and player4_position_history[-1] and player4_position_history[-1]+dice <=16:
        player4_position_history.append(player4_position_history[-1]+dice)
    else:
        player4_position_history.append(dice)
    player4_history.append(dice)
  
    print("########player 4######")
    print("dice history : ", player4_history)
    print("posion history : ", player4_position_history)



def history():
    print("player 1 :")
    print("dice history : ", player1_history)
    print("posion history : ", player1_position_history)
    
    print("player 2 :")
    print("dice history : ", player2_history)
    print("posion history : ", player2_position_history)
    
    print("player 3 :")
    print("dice history : ", player3_history)
    print("posion history : ", player3_position_history)
    
    print("player 4 :")
    print("dice history : ", player4_history)
    print("posion history : ", player4_position_history)


def main_game():
    print("WellCome Dice Game:")
    print("1. Continue")
    print("2. Exist")
    print("3. Hisory")
    print("***************GAME START**********")
    while 1:
        n = ''
        for i in range(4):
            print('\n\n')
            n = input("Enter the number(1, 3) : ")
            if '1' in n:             
                dice = getdice()
                if i == 0:
                    player1(dice)
                if i == 1:
                    player2(dice)
                if i == 2:
                    player3(dice)
                if i == 3:
                    player4(dice)

            elif '2' in n:
                print("game is stop")
                break
            elif '3' in n:
                history()
            else:
                print("invalid input")
        if '2' in n:
            break



main_game()
