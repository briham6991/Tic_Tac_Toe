class Move:
    def __init__(self, player, symbol, from_cell, to_cell):
        self.__player = player
        self.__symbol = symbol
        self.__from_cell = from_cell # Initially this will be None but for other moves this would be not None
        self.__to_cell = to_cell # when will this be used
        # TODO: see would this need current cell as well as attribute?


    @property
    def player(self):   
        return self.__player
    
    @player.setter
    def player(self, player):
        self.__player = player
    
    @property
    def symbol(self):
        return self.__symbol
    
    @symbol.setter
    def symbol(self, symbol):
        self.__symbol = symbol

    @property
    def from_cell(self):
        return self.__from_cell
    
    @from_cell.setter
    def from_cell(self, cell):
        self.__from_cell = cell

    @property
    def to_cell(self):
        return self.__to_cell
    
    @to_cell.setter
    def to_cell(self, cell):
        self.__to_cell = cell
