from abc import ABC, abstractmethod

class WinningStrategy(ABC):
    
    @abstractmethod
    def check_winner(self, board, player): 
#Understand this part why these are given. Here only player is required to test the winner not the list
        pass