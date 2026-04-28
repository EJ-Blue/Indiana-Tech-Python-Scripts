import random

playagain = "Y"

print("Welcome to Dice Roll!")
input("Press Enter to start") 
playerlist = []
playerscorelist = [] 
finalscorelist = []
p1score_list = []
p2score_list = [] 
comscore_list = [] 
P1FinalScore = 0
P2FinalScore = 0 
COMFinalScore = 0
roundCounter = 0
while playagain == "Y":
    option = int(input("Press 1 for player vs player\nPress 2 for player vs computer\nPress 3 for Multiplayer\nPress 0 to not play"))
    
    #If you don't want to Play
    if option == 0:
        print("Understandable! Have a nice day!") 
        break
    
    #We have Have to Control How many rounds
    rounds = int(input("How many rounds do you wanna play for ? (Max amount: 10)"))
    while (rounds > 10 or rounds < 1):
        rounds = int(input("Please choose a number between 1 and 10 ")) 
    
    
    if option == 1:
        #Enters the name of each player
        player1name = input("Enter your name = ")
        player2name = input("Enter your name = ")
        
        #Each Player gets two rolls
        for rep in range(1,rounds+1):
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
            
            #Multiplies the two rolls    
            P1score = player1roll1 * player1roll2
            P2score = player2roll1 * player2roll2
            
            #Displays summaries of each round    
            print("Round ", rep," Summary")
            print(f"{player1name}'s score is {P1score}.")
            print(f"{player2name}'s score is {P2score}.")
            
            #Adding each final score to a list for each player
            p1score_list.append(P1score);
            p2score_list.append(P2score);
            
            #Adds up scores from each round     
            P1FinalScore += P1score
            P2FinalScore += P2score
            
            #Counts up how many rounds
            roundCounter += 1
            
            #At the end of each round, this will ask the user whether they want to continue
            users_choice = int(input("Do you want to continue?\n Press 1 to continue or 0 to drop.\n"))
            if users_choice == 1:
                continue
            elif users_choice == 0:
                print("Thnaks for Playing!")
                break
        
        print("-----------------------------------------------------------------")
        print("Final Summary")
        
        """Score Board"""
        
        #Number of rounds player(s) have done
        rounds = roundCounter
        
        #Displays the rounds and the score for each player
        print(f"Player   | {player1name} | {player2name}")
        for i in range(rounds):
            print(f"Round: {i+1} | {p1score_list[i]} | {p2score_list[i]}" )
        
        #Determines who's the winner
        print(f"{player1name}'s final score is {P1FinalScore}")
        print(f"{player2name}'s final score is {P2FinalScore}")
        if P1FinalScore > P2FinalScore: 
            print(f"{player1name} Wins")
        elif P1FinalScore == P2FinalScore: 
            print("It's a draw")
        else:
            print(f"{player2name} Wins") 
        
        #Will ask if you want to play again
        playagain = input("Would you like to play again Y/N ") 
        
    elif option == 2:
        #One player has to enter their name
        player1name = input("Enter your name = ")
        
        for rep in range(1,rounds+1):
            input(f"Alright {player1name}, Press Enter to roll....")
            player1roll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
            input(f"{player1name} rolled {player1roll1}")
            player1roll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
            input(f"{player1name} rolled {player1roll2}")
            COMroll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
            print(f"Computer rolled {COMroll1}")
            COMroll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
            print(f"Computer rolled {COMroll2}")
            
            
            
            P1score = player1roll1 * player1roll2
            COMscore = COMroll1 * COMroll2
            
            print("Round ", rep," Summary")
            print(f"{player1name}'s score is {P1score}.")
            print(f"Computer's score is {COMscore}.")
            
            p1score_list.append(P1score);
            comscore_list.append(COMscore);
            
            P1FinalScore += P1score
            COMFinalScore += COMscore 
            
            roundCounter += 1

            
            users_choice = int(input("Do you want to continue? \n Press 1 to continue and 0 to drop.\n"))
            if users_choice == 1:
                continue
            elif users_choice == 0:
                print("Thanks For Playing!")
                break
        
        
        print("-----------------------------------------------------------------")
        print("Final Summary")
        
        """Score Board"""
        
        rounds = roundCounter
        
        print(f"Player   | {player1name} | Computer")
        for i in range(rounds):
            print(f"Round: {i+1} | {p1score_list[i]} | {comscore_list[i]}" )
            
        print(f"{player1name}'s final score is {P1FinalScore}")
        print(f"Computer's final score is {COMFinalScore}")
        
        if P1FinalScore > COMFinalScore:
            print(f"{player1name} Wins")
        elif P1FinalScore == COMFinalScore: 
            print("It's a draw")
        else:
            print(f"Computer Wins") 
            
        playagain = input("Would you like to play again Y/N ") 
    
    elif option == 3:
        playercount = int(input("How many will be playing today? "))
        for i in range(playercount):
            playername = input("Please enter your name: ")
            playerlist += [playername]
        for rep in range(0,rounds):
            for items in playerlist:
                input(f"Alright {items}, Press Enter to roll....")
                playerroll1 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
                input(f"{items} rolled {playerroll1}")
                playerroll2 = random.choice([1,2,3,4,5,6,7,8,9,10,11,12])
                input(f"{items} rolled {playerroll2}")
        
                Multiscore = playerroll1 * playerroll2
                print(Multiscore)
        
                print("Round ", rep+1," Summary")
                print(f"{items}'s score is {Multiscore}.")
        
                playerscorelist.append(str(Multiscore));
        
                #MultiFinalScore += Multiscore
                #print(playerscorelist)
                #print(MultiFinalScore)
        
            '''for score in finalscorelist:
                MultiFinalScore += playerscorelist'''
        
            roundCounter += 1
            users_choice = int(input("Do you want to continue?\nPress 1 to continue or 0 to drop.\n"))
            if users_choice == 1:
                continue
            elif users_choice == 0:
                print("Thnaks for Playing!")
                break
        print("-----------------------------------------------------------------")
        print("Final Summary")
        
        """Score Board"""
        
        rounds = roundCounter
        table_names = '\t | \t'.join(playerlist)
        #table_score = '\t | \t'.join(playerscorelist)
        
        print(f"Player: {table_names}")
        
        #playerscorelist
        result=[]
        for i in range(0,len(playerscorelist),len(playerlist)):
            result.append(playerscorelist[i:i+len(playerlist)])
        
        for item in result:
            temp_score = "\t | \t".join(item)
            print(f"Round Score: {temp_score}")
        
        print(result)
        
        
        for i in range(len(result[0])):
            subtotal = 0
            for sublist in result:
                subtotal += int(sublist[i])
            finalscorelist.append(subtotal)
        print(finalscorelist)
        
        winner_score = max(finalscorelist)
        print(winner_score)
        
        for winner in range(len(finalscorelist)):
          if finalscorelist[winner] == winner_score:
            print(f"The winner is {playerlist[winner]}! ") 
        playagain = input("Would you like to play again Y/N ")  



