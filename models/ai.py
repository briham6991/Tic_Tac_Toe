from player import Player   
from player_type import PlayerType
from ai_level import AILevel

class AI(Player):
    def __init__(self, name, symbol):
        super().__init__(name, symbol, player_type=PlayerType.AI)
        self.__ai_level = AILevel.EASY  # Additional attribute specific to AI players  


    #NOTE: Other getter methods will be inherited from Player class 

    @property
    def ai_level(self):
        return self.__ai_level
    """Setters not required as these would be set only at the time of creation of AI player"""
    


    