import random
from src.game import Game

class Bot:
    def __init__(self, config, stone):
        self.config = config
        self.stone = stone
    
    def make_move(self, game: Game):
        def rand_value():
            return random.randint(0, self.config['board_size'] - 1)
        #move = (rand_value(), rand_value())
        move = (5, 5)
        is_valid_move = game.is_valid_input(self.stone, move[0], move[1])
        print(move, is_valid_move)
        while not is_valid_move:
            move = (rand_value(), rand_value())
            is_valid_move = game.is_valid_input(self.stone, move[0], move[1])
            print(move, is_valid_move)
        
        return move