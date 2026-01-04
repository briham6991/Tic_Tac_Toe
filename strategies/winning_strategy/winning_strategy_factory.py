from strategies.winning_strategy.column_win_strategy import ColumnWinningStrategy
from strategies.winning_strategy.row_win_strategy import RowWinningStrategy
from strategies.winning_strategy.diagonal_win_strategy import DiagonalWinningStrategy
#NOTE: How to import these all modules at once. also is it necessaryu that i should be referring it from the start of PATH

class FactoryWinningStrategy:

    @staticmethod
    def get_winning_strategies(win_strategy_type):
        win_strategy_type = win_strategy_type.upper()

        if win_strategy_type == "ROW":
            return RowWinningStrategy()
        
        elif win_strategy_type == "COL":
            return ColumnWinningStrategy()
        
        elif win_strategy_type == "DIAG":
            return DiagonalWinningStrategy()
        
        elif win_strategy_type == "ALL":
            return [RowWinningStrategy(),ColumnWinningStrategy(), DiagonalWinningStrategy()]
        
        else:
            raise ValueError(f"Invalid winning strategy_provided!: {win_strategy_type}")