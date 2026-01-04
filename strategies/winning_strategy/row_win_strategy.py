from strategies.winning_strategy.winning_strategies import WinningStrategy

class RowWinningStrategy(WinningStrategy):

# NOTE: Constructor not reqired as this is strategy if in case this had required data it could have been passed while calling check_winner method
    # def __init__(self, board, player):
    #     self.__board = board
    #     self.__player = player

    def check_winner(self, board, move): # NOTE: Move is provided to know symbol, player and location of cell
        # board is a board object
        # move is a move object

        pass