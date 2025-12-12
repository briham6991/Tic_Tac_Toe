from player import Player   
from player_type import PlayerType
from bot_level import BotDifficulty 

class Bot(Player):
    def __init__(self, name, symbol):
        super().__init__(name, symbol) # so that we can reuse the code of parent class
        self._player_type = PlayerType.BOT
        self.__difficulty_level = BotDifficulty.MEDIUM  # Additional attribute specific to Bot players
        #NOTE: I have not used string in difficulty level to avoid typo issues

    @property
    def difficulty_level(self):
        return self.__difficulty_level
    
    @difficulty_level.setter
    def difficulty_level(self, difficulty_level):
        self.__difficulty_level = difficulty_level
