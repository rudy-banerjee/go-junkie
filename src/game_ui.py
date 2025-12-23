from src.game import Game
from src.utils import Stone
from src.bot import Bot

class GameUI(object):
    '''
    Main interface between the game and the players
    '''
    def __init__(self, config):
        # the config object
        self.config = config

        # the game object
        self.game = Game(config)

        # store which player's turn it is
        self.turn = Stone.BLACK

        # check if AI is enabled, will alwaus be white for now
        self.ai_enabled = config['ai']['enabled']

    def play(self):
        '''
        Start the game of Go. Two players alternate turns placing stones on the board
        until the game is over.
        '''
        bot = None
        if self.ai_enabled:
            bot = Bot(self.config, Stone.WHITE)
        try:
            while not self.game.is_over():
                is_turn_over = False
                self.game.render_board()

                while not is_turn_over:
                    if self.ai_enabled and self.turn == Stone.WHITE:
                        print("Bot thinking...")
                        move = bot.make_move(self.game)
                        print(f"Bot made move ({move[1]}, {move[0]})")
                    else:
                        move = self._prompt_move()
                    if move == 'pass':
                        self.game.pass_turn()
                        is_turn_over = True
                    else:
                        is_turn_over = self._place_stone(move)

                self._switch_turns()
        except KeyboardInterrupt as e:
            print("Quitting game...")
            self._display_result()
            return

        self._display_result()

    def _display_result(self):
        '''
        Show the result of the game including the scores and winner
        '''
        scores = self.game.get_scores()
        black_score = scores[Stone.BLACK]
        white_score = scores[Stone.WHITE]

        print(f'Black score: {black_score}')
        print(f'White score: {white_score}')

        if black_score == white_score:
            print('The result is a tie!')
        else:
            winner = Stone.BLACK if black_score > white_score else Stone.WHITE
            winner = self._get_player_name(winner)
            print(f'The winner is {winner}!')        

    def _place_stone(self, move):
        '''
        Place a stone at the specified coordinate. Return True if it is valid
        '''
        y, x = move
        try:
            if self.turn == Stone.BLACK:
                self.game.place_black(y, x)
            elif self.turn == Stone.WHITE:
                self.game.place_white(y, x)
            is_turn_over = True
        except Exception as e:
            print(e)
            is_turn_over = False
        return is_turn_over

    def _get_player_name(self, stone):
        '''
        Return the player name for the specified stone
        '''
        return 'Black' if stone == Stone.BLACK else 'White'

    def _switch_turns(self):
        '''
        Swap the turn
        '''
        self.turn = Stone.BLACK if self.turn == Stone.WHITE else Stone.WHITE
        
    def _prompt_move(self):
        '''
        Prompt a user input move. The input format is one of
            - "pass" to pass for the current player   or
            - "y x" to place a stone at the specified coordinate
        The prompt repeats until a valid input is given
        '''
        move = None
        player = self._get_player_name(self.turn)
        while not self._is_valid_input(move):
            print('Please input a valid move'
            '(enter "pass" to pass or "y x" to place a stone at the coordinate (y, x))')
            move = input(f'{player} move: ')
        
        return self._parse_move(move)
    
    def _is_valid_input(self, move):
        '''
        Check if the given input would give a valid move, in terms of placing a stone
        on the board
        '''
        if move == 'pass':
            return True
        try:
            y, x = self._parse_coordinates(move)
            return self.game.is_within_bounds(y, x)
        except:
            return False

    def _parse_coordinates(self, move):
        '''
        Parse the coordinate input into (y, x) valid coordinates
        '''
        y, x = move.strip().split()
        y = self._label_to_coord(y)
        x = self._label_to_coord(x)
        return y, x
    
    def _label_to_coord(self, label):
        '''
        Translate an individual input coordinate into a valid one.
        The labels are given as 0, 1, 2, ... , 9, A, B, ...
        This helper translates all labels into integer coordinates
        Eg. _label_to_coord('9') --> 9
            _label_to_coord('A') --> 10
            _label_to_coord('C') --> 12
        '''
        if label.isnumeric():
            coord = int(label)
            if coord >= 10:
                raise InvalidInputException
            return int(label)
        if label.isalpha() and label >= 'A':
            diff = ord(label) - ord('A')
            if diff < 0:
                raise InvalidInputException
            return 10 + diff
        raise InvalidInputException

    def _parse_move(self, move):
        '''
        Parse an arbitrary input
        '''
        if move == 'pass':
            return move
        return self._parse_coordinates(move)
