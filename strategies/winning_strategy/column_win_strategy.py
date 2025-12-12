from winning_strategies import WinningStrategy

class ColumnWinningStrategy(WinningStrategy):

#Constructor required
    def __init__(self, board, player):
        self.__board = board
        self.__player = player

    def check_winner(self, board, player): 
        pass