from strategies.starting_strategy.random_start_strategy import RandomStartingStrategy
from strategies.starting_strategy.first_come_start_strategy import FirstComeStartingStrategy   

class FactoryStartStrategy:

    """Here i have not started the constructor as i would have to pass that using clients input"""
    @staticmethod
    def get_start_strategy(strategy_type):
        if strategy_type == "RANDOM":
            return RandomStartingStrategy()
        elif strategy_type == "FIFO":
            return FirstComeStartingStrategy()
        else:
            raise ValueError("Unknown strategy type")