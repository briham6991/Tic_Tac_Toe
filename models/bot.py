from player import Player   
from player_type import PlayerType
from bot_level import BotDifficulty 

class Bot(Player):
    def __init__(self, name, symbol):
        super().__init__(name, symbol, player_type=PlayerType.BOT)
        self.__difficulty_level = BotDifficulty.EASY  

    #NOTE: Other getter methods will be inherited from Player class    

    @property
    def difficulty_level(self):
        return self.__difficulty_level
    
    """Setters not required as these would be set only at the time of creation of bot player"""
    # @difficulty_level.setter 
    # def difficulty_level(self, difficulty_level):
    #     self.__difficulty_level = difficulty_level
