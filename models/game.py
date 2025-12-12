from board import Board
from game_state import GameState

# NOTE: In the below process i dont have to take winner, list_of_moves, \
# game_status(other than starting part. also does starting make any sense), \
# current_player as input from outside while creating game object. \
# They can be set to default values initially and can be updated later using setters.

class Game:
    def __init__(self, board, player_list, winning_strategies, starting_strategies):
    #Here i am directly accepting the board this i could have initialised here as well \
    # if i had gotten the size
        self.__board = board 
    #So-->  self.__board = Board(size) NOTE
        self.__player_list = player_list
        self.__winning_strategies = winning_strategies
        self.__starting_strategies = starting_strategies
        self.__list_of_moves = list() #: SEE This and cell list how to implement them
        self.__winner = None
        self.__game_status = GameState.STARTED
        self.__current_player = None # NOTE: At the start this will be checked by using the starting strategy

    

    