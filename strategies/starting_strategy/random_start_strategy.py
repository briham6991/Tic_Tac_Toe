from strategies.starting_strategy.starting_strategies import StartingStrategies
import random

class RandomStartingStrategy(StartingStrategies):

# Constructor required
    # def __init__(self, board, list_of_player):
    #     self.__board = board
    #     self.__player_list = list_of_player

    def select_start_player(self, player_list): 
    # Created private cause i would not be calling it from outside. would be called by its own object
        if player_list is not None:
            starting_player = random.choice(player_list)
            for index, player in enumerate(player_list):
                if player == starting_player:
                    return index # Returning index of player which would start the game
        raise ValueError("Player list not provided")


