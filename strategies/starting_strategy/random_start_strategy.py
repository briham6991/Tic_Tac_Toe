from starting_strategies import StartingStrategies
import random

class RandomStartingStrategy(StartingStrategies):

# Constructor required
    def __init__(self, board, list_of_player):
        self.__board = board
        self.__player_list = list_of_player

    def __start_game(self): 
    # Created private cause i would not be calling it from outside. would be called by its own object
        if self.__player_list is not None:
            starting_player = random.choice(self.__player_list)
            return starting_player
        raise ValueError("Player list not provided")


