import random
playerlist = []
playerscorelist = []
finalscorelist = []

roundCounter = 0
rounds = int(input("How many rounds do you wanna play for ? (Max amount: 10)"))
while (rounds > 10 or rounds < 1):
    rounds = int(input("Please choose a number between 1 and 10 "))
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
    
        #print("Round ", rep," Summary")
        print(f"{items}'s score is {Multiscore}.") 
    
        playerscorelist.append(str(Multiscore));
                    
        #MultiFinalScore += Multiscore
        print(playerscorelist)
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
    print(f"Round  : {temp_score}")

print(result)   


for i in range(len(result[0])):
    subtotal = 0
    for sublist in result:
        subtotal += int(sublist[i])
    finalscorelist.append(subtotal)
#print(finalscorelist)
for item in finalscorelist:
    #temp_score = "\t | \t".join(item)
    print(f"Final Score  : {item}")
winner_score = max(finalscorelist)
print(winner_score)
