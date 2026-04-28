import random

class Player:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def roll_dice(self):
        return random.randint(1, 12)

    def roll_and_record_score(self):
        roll1 = self.roll_dice()
        roll2 = self.roll_dice()
        score = roll1 * roll2
        self.scores.append(score)
        return roll1, roll2, score

class Game:
    def __init__(self):
        self.players = []
        self.rounds = 0

    def get_rounds(self):
        rounds = int(input("How many rounds do you want to play for? (Max amount: 10): "))
        while rounds not in range(1, 11):
            rounds = int(input("Please choose a number between 1 and 10: "))
        self.rounds = rounds

    def get_players(self):
        player_count = int(input("How many will be playing today? "))
        for i in range(player_count):
            name = input("Please enter your name: ")
            self.players.append(Player(name))

    def play_round(self):
        for player in self.players:
            input(f"Alright {player.name}, Press Enter to roll....")
            roll1, roll2, score = player.roll_and_record_score()
            print(f"{player.name} rolled {roll1} and {roll2}, score: {score}")

    def play_game(self):
        self.get_rounds()
        self.get_players()
        for _ in range(self.rounds):
            self.play_round()
        print("Thnaks for Playing!")

    def print_final_summary(self):
        print("-----------------------------------------------------------------")
        print("Final Summary")
        print("Player\t|\tScores")
        for player in self.players:
            scores = "\t|\t".join(map(str, player.scores))
            print(f"{player.name}\t|\t{scores}")

def main():
    game = Game()
    game.play_game()
    game.print_final_summary()

if __name__ == "__main__":
    main()

