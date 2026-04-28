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
    def __init__(self,rolls=0):
        self.rolls = rolls
    def all_scores(self):
        players= int(input("How many players? __"))
        r = int(input("rounds: "))
        allscorelist = [(random.randint(1,12),random.randint(1,12)) for player in range(players) for item in range(r)]
        addedscores = [i * j for (i,j) in allscorelist]
        finalscores = []
        for i in range(players):
            finalscores.append(sum(addedscores[i::players]))
        print(allscorelist)
        print(finalscores)
'''
    def get_score(self):
        for i in self.finalscores:
            print(i)'''
class Datebases:
    def __init__(self):
        self.playerandscore = {}


def game_on():
    print(Game())
    george = input("Press Y or N: ")
    if george.upper() == "Y":
      Rounds().all_scores()
    elif george.upper() == "N":
      print("Understandable have a nice day")
    #Rounds().get_score()

game_on()

