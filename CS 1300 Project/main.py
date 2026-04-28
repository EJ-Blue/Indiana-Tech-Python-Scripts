import random

playagain = "Y"

print("Welcome to Dice Score!") 
input("Press Enter to start")
while playagain == "Y":
    option = int(input("Press 1 for player vs player. Press 2 for player vs computer."))

    if option == 1:
        player1name = input("Enter your name = ")
        player2name = input("Enter your name = ")
        
        
        #Round 1
        input(f"Alright {player1name}, Press Enter to roll....")
        player1roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        input(f"{player1name} rolled {player1roll1}")
        player1roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll2}")
        input(f"Alright {player2name}, Press Enter to roll....")
        player2roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        input(f"{player2name} rolled {player2roll1}")
        player2roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player2name} rolled {player2roll2}")
        
        
        P1score1 = player1roll1 * player1roll2 
        P2score1 = player2roll1 * player2roll2
        
        print("Round 1 Summary")
        print(f"{player1name}'s score is {P1score1}.")
        print(f"{player2name}'s score is {P2score1}.")
        
        
        #Round 2
        input(f"Alright {player1name}, Press Enter to roll....")
        player1roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll1}")
        player1roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll2}")
        input(f"Alright {player2name}, Press Enter to roll....")
        player2roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player2name} rolled {player2roll1}")
        player2roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player2name} rolled {player2roll2}")
        
        P1score2 = player1roll1 * player1roll2
        P2score2 = player2roll1 * player2roll2
        
        print("Round 2 Summary") 
        print(f"{player1name}'s score is {P1score2}.")
        print(f"{player2name}'s score is {P2score2}.")
        
        
        #Round 3
        input(f"Alright {player1name}, Press Enter to roll....")
        player1roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll1}")
        player1roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll2}")
        input(f"Alright {player2name}, Press Enter to roll....")
        player2roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player2name} rolled {player2roll1}")
        player2roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player2name} rolled {player2roll2}")
        
        P1score3 = player1roll1 * player1roll2
        P2score3 = player2roll1 * player2roll2
        print("Round 3 Summary")
        print(f"{player1name}'s score is {P1score3}.")
        print(f"{player2name}'s score is {P2score3}.")
        
        #Final Results
        P1Fullscore = P1score1 + P1score2 + P1score3 
        P2Fullscore = P2score1 + P2score2 + P2score3
        
        print("Final Summary")
        print(f"{player1name}'s Final Score is {P1Fullscore}")
        print(f"{player2name}'s Final Score is {P2Fullscore}")
        if P1Fullscore > P2Fullscore:
            print(f"{player1name} Wins!")
        elif P1Fullscore == P2Fullscore:
            print("It's a draw!")
        else:
            print(f"{player2name} Wins!") 
    else:
        player1name = input("Enter your name = ")
        
        #Round 1
        input(f"Alright {player1name}, Press Enter to roll....")
        player1roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        input(f"{player1name} rolled {player1roll1}")
        player1roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll2}")
        COMroll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        print(f"Computer rolled {COMroll1}")
        COMroll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        print(f"Computer rolled {COMroll2}")
        
        
        P1score1 = player1roll1 * player1roll2 
        COMscore1 = COMroll1 * COMroll2
        
        print("Round 1 Summary")
        print(f"{player1name}'s score is {P1score1}.")
        print(f"Computer's score is {COMscore1}.")
        
        
        #Round 2
        input(f"Alright {player1name}, Press Enter to roll....")
        player1roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        input(f"{player1name} rolled {player1roll1}")
        player1roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll2}")
        COMroll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        print(f"Computer rolled {COMroll1}")
        COMroll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        print(f"Computer rolled {COMroll2}")
        
        
        P1score2 = player1roll1 * player1roll2 
        COMscore2 = COMroll1 * COMroll2
        
        print("Round 2 Summary")
        print(f"{player1name}'s score is {P1score2}.")
        print(f"Computer's score is {COMscore2}.")
        
        
        #Round 3
        input(f"Alright {player1name}, Press Enter to roll....")
        player1roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        input(f"{player1name} rolled {player1roll1}")
        player1roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        input(f"{player1name} rolled {player1roll2}")
        COMroll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12]) 
        print(f"Computer rolled {COMroll1}")
        COMroll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
        print(f"Computer rolled {COMroll2}")
        
        
        P1score3 = player1roll1 * player1roll2 
        COMscore3 = COMroll1 * COMroll2
        
        print("Round 3 Summary")
        print(f"{player1name}'s score is {P1score3}.")
        print(f"Computer's score is {COMscore3}.")
        
        #Final Results
        P1Fullscore = P1score1 + P1score2 + P1score3 
        COMFullscore = COMscore1 + COMscore2 + COMscore3 
        
        print("Final Summary")
        print(f"{player1name}'s Final Score is {P1Fullscore}")
        print(f"Computer's Final Score is {COMFullscore}")
        if P1Fullscore > COMFullscore:
            print(f"{player1name} Wins!")
        elif P1Fullscore == COMFullscore:
            print("It's a draw!")
        else:
            print("Computer Wins!") 

    playagain = input("Would you like to play again Y/N ")











