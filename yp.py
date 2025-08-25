import random
import time

class Board:
    def __init__(self, size=100):
        self.size = size
        self.snakes = {
            98: 28,
            95: 24,
            92: 51,
            83: 19,
            73: 1,
            69: 33,
            64: 36,
            59: 17,
            55: 7,
            52: 11
        }
        self.ladders = {
            2: 38,
            4: 14,
            9: 31,
            21: 42,
            28: 84,
            36: 44,
            51: 67,
            71: 91,
            80: 100
        }

    def check_snake_or_ladder(self, position):
        if position in self.snakes:
            print(f"Oops! Snake at {position} 🐍 going down to {self.snakes[position]}")
            return self.snakes[position]
        elif position in self.ladders:
            print(f"Yay! Ladder at {position} 🪜 going up to {self.ladders[position]}")
            return self.ladders[position]
        return position

class Player:
    def __init__(self, name):
        self.name = name
        self.position = 0

    def move(self, steps):
        self.position += steps
        if self.position > 100:
            self.position = 100 - (self.position - 100)
        print(f"{self.name} moves to {self.position}")

    def set_position(self, position):
        self.position = position
        print(f"{self.name} is now at {self.position}")

    def has_won(self):
        return self.position == 100

class Dice:
    def roll(self):
        return random.randint(1, 6)

class SnakeAndLadderGame:
    def __init__(self, players):
        self.board = Board()
        self.players = [Player(name) for name in players]
        self.dice = Dice()
        self.game_over = False

    def play(self):
        print("🎲 Starting Snake and Ladder Game!")
        while not self.game_over:
            for player in self.players:
                input(f"\n{player.name}'s turn. Press Enter to roll the dice...")
                roll = self.dice.roll()
                print(f"{player.name} rolled a {roll}")
                player.move(roll)
                new_pos = self.board.check_snake_or_ladder(player.position)
                player.set_position(new_pos)

                if player.has_won():
                    print(f"\n🏆 {player.name} has won the game! 🎉")
                    self.game_over = True
                    break

                time.sleep(1)  # Optional pause for better UX

if __name__ == "__main__":
    player_names = []
    num_players = int(input("Enter number of players: "))
    for i in range(num_players):
        name = input(f"Enter name for player {i + 1}: ")
        player_names.append(name)

    game = SnakeAndLadderGame(player_names)
    game.play()
