import random
class Game:
    def __init__(self,rolls=0):
        self.rolls = rolls
    def __str__(self):
        return "Welcome friend(s), would you like to play? "

class Player(Game):
    def __init__(self,name):
        self.name = name
class Rounds(Game):
    playerandscore = {}
    def __init__(self,rolls=0):
        self.rolls = rolls
    def all_scores(self):
        while True:
            players = int(input("How many players? __"))
            if players > 8:
               print("Max of 8 players please. Please re-enter number of players")
               continue 
               
            playername = []
            for name in range(players):
                username = input("Say your name: ")
                playername.append(username)
            r = int(input("rounds: "))
            if r > 10 or r < 1:
               print("Please choose a number between 1 and 10. Please re-enter number of rounds")
               continue
           
            allscorelist = [(random.randint(2,12),random.randint(2,12)) for player in range(players) for item in range(r)]
            addedscores = [i * j for (i,j) in allscorelist]
            finalscores = []
            print("Added score is:" , addedscores)
            for player in playername:
                #score_list=[] 
                for round in range(0,r):
                  Rounds.playerandscore[player]=addedscores[playername.index(player)::len(playername)]
                    
            #print(f"added scores is {self.addedscores}")
            print(Rounds.playerandscore)
            for i in range(players):
                finalscores.append(sum(addedscores[i::players]))
            return self.playerandscore
            exit()
            '''
            yesno = input("Would you like to play again. Please enter 'y' or 'n': ")
            if yesno == 'n':
               print("No more rounds remain. Thank you for playing")
               exit()
            else:
               continue
            '''
class Datebases:
    def __init__(self):
        self.playerandscore = {}


def game_on():
    print(Game())
    choice = input("Press Y or N: ")
    if choice.upper() == "Y":
      #players,r = Rounds().all_scores()
      for player, score in Rounds().all_scores().items():
            input(f"Alright {player}, Press Enter to roll....")
            input(f"{player} rolled {self.allscorelist()} ")#insert a container that will pick the exact roll from the dictionary
            users_choice = int(input("Do you want to continue?\nPress 1 to continue or 0 to drop.\n"))
            if users_choice == 1:
                continue
            elif users_choice == 0:
                print("Thnaks for Playing!")
                break
    elif choice.upper() == "N":
      print("Understandable have a nice day")
    #Rounds().get_score()
game_on()



