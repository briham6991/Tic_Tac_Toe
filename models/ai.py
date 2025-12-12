from player import Player   
from player_type import PlayerType
from ai_level import AILevel

class AI(Player):
    def __init__(self, name, symbol):
        super().__init__(name, symbol) # Reuse the code of parent class
        self._player_type = PlayerType.AI
        self.__ai_level = AILevel.EASY  # Additional attribute specific to AI players  

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        self._name = name

    @property
    def symbol(self):
        return self._symbol
    
    @symbol.setter
    def symbol(self, symbol):
        self._symbol = symbol       

    @property
    def player_type(self):
        return self._player_type        
    
    @player_type.setter
    def player_type(self, player_type):
        self._player_type = player_type
    