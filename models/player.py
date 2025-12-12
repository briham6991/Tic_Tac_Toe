from player_type import PlayerType

class Player:
    def __init__(self, name, symbol):
        self._name = name
        self._symbol = symbol
        self._player_type = PlayerType.HUMAN  # Default type is HUMAN