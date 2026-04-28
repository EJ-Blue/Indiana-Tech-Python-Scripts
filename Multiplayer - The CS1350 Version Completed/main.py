import random
class Player:
    def __init__(self,playername):
        self.playername = playername
    def get_playername(self):
        self.playername = []
class Rounds(Player):
    playerandscore = {}
    playerandfinal = {}

    def __init__(self,rolls=0,playername=[],nor=0):
        self.rolls = rolls
        self.playername = playername
        self.number_of_rounds = nor
   
    def begin_game(self):
      while True:
          try:
            self.players = int(input("How many players?:  "))
            if self.players > 8:
                print("Max of 8 players please. Please re-enter number of players.")
                continue
            elif self.players < 1:

                print("At least one player is required. Please re-enter number of players.")
                continue
            else:
              # If the number of players is valid, exit the loop
              break
          except ValueError:
              # If the input is not an integer, print an error message
              print("Invalid input. Please enter a valid number.")

      # Get player names
      self.playername = []
      for _ in range(self.players):
          username = input("Say your name: ")
          self.playername.append(username)

      # Ask for the number of rounds
      while True:
          try:
              self.r = int(input("How many rounds?:  "))
              if self.r > 10 or self.r < 1:
                  print("Please choose a number between 1 and 10. Please re-enter number of rounds.")
                  continue

              # If the number of rounds is valid, exit the loop
              self.number_of_rounds = self.r
              break

          except ValueError:
              # If the input is not an integer, print an error message
              print("Invalid input. Please enter a valid number.")

    def all_scores(self): # display the rolls that have already happened
            self.allrollslist = [[random.randint(2,12),random.randint(2,12)] for player in range(self.players) for item in range(self.r)]
            self.addedscores = [i * j for (i,j) in self.allrollslist]
            self.finalscores = []
            #print(self.finalscores)
            for player in self.playername:
                #score_list=[]
                for round in range(0,self.r):
                  Rounds.playerandscore[player]=self.addedscores[self.playername.index(player)::len(self.playername)]

            #print(f"added scores is {self.addedscores}")
            #break
            #exit()

    def get_allscorelist(self):
      for i in range(self.players):
        self.finalscores.append(sum(self.addedscores[i::self.players]))
      #print(self.finalscores)
      for player in range(len(self.playername)):
          Rounds.playerandfinal[self.playername[player]]=self.finalscores[player]
      #print(Rounds.playerandfinal)

def game_on():
  Game_object_1 = Rounds()
  Game_object_1.begin_game()
  Game_object_1.all_scores()
  print()
  Game_object_1.get_allscorelist()

  with open('finalscores.txt', mode='w') as final:
      
      final.write('Final Scores\n')
      for name, score in Game_object_1.playerandfinal.items():
          final.write(f'{name} : {score}\n')  

  i=0
  name_position=0
  
  for reps in range(Game_object_1.r):
    for something in Game_object_1.allrollslist[i:Game_object_1.players + i]:
      print(f"{something[0]} and {something[1]} were rolled by {Game_object_1.playername[name_position]}")
      name_position+=1
      if name_position == len(Game_object_1.playername):
        name_position = 0

    i+=len(Game_object_1.playername)
    
    do_it_again = int(input("Do you want to continue?\nPress 1 to continue or 0 to drop.\n"))
    if do_it_again == 1:
      pass
    elif do_it_again == 0:
      print("Thanks for Playing!")
      break
  
  winner = max(Game_object_1.playerandfinal, key=Game_object_1.playerandfinal.get)
  print(f'The winner is {winner}!')

game_on()