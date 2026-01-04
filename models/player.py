from player_type import PlayerType

class Player:
    def __init__(self, name, symbol, player_type = PlayerType.HUMAN):
        self._name = name
        self._symbol = symbol
        self._player_type = player_type# Default type is HUMAN

    #NOTE: Setting of attributes not required as this would not be changed later on once the game starts

    #CASE1: This could be changed when the match has not started
    # NOTE: Readonly property: This would be inherited by child classes as well. so no need to redefine

    @property 
    def player_type(self):
        return self._player_type
    
    @property
    def name(self):
        return self._name
    
    @property
    def symbol(self):
        return self._symbol
