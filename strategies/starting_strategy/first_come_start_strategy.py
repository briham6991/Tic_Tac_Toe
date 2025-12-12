from starting_strategies import StartingStrategies

class FirstComeStartingStrategy(StartingStrategies):

# Constructor required, if i had not created it than it would need arguments in every function that\
# would make
    def __init__(self, board, list_of_player):
        self.__board = board
        self.__player_list = list_of_player

    def start_game(self):
        #TODO: Validate at least two players exist otherwise the game wont start
        if self.__player_list is not None:
            return self.__player_list[0] # Need to check if multiple players included
        raise ValueError("Player list not provided")