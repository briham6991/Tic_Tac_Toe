from abc import ABC, abstractmethod

class WinningStrategy(ABC):
    
    @abstractmethod
    def check_winner(self, board, player): # Understand this part why these are given
        pass