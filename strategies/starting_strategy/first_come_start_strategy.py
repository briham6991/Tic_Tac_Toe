from strategies.starting_strategy.starting_strategies import StartingStrategies

class FirstComeStartingStrategy(StartingStrategies):

# Constructor required, if i had not created it than it would need arguments in every function that\
# would make
    # def __init__(self, board, list_of_player):
    #     self.__board = board
    #     self.__player_list = list_of_player

    def select_start_player(self, player_list):
        #TODO: Validate at least two players exist otherwise the game wont start
        if player_list is not None:
            index = 0
            return index # Need to check if multiple players included
        raise ValueError("Player list not provided")