import random
from src.game import Game

class Bot:
    def __init__(self, config, stone):
        self.config = config
        self.stone = stone
    
    def make_move(self, game: Game):
        def rand_value():
            return random.randint(0, self.config['board_size'] - 1)
        move = (rand_value(), rand_value())
        while not game.is_valid_input(move[0], move[1]):
            move = (rand_value(), rand_value())
        
        return move