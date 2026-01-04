class Move:
    def __init__(self, player, to_cell):
        self.__player = player
        # self.__symbol = symbol #NOTE: Symbol not required as it will be catered by Player only
        #NOTE: Only to_cell can also do the work. from_cell would be redundant without this i also move can be created
        # self.__from_cell = from_cell
        self.__to_cell = to_cell

    
        # TODO: see would this need current cell as well as attribute?


    """If i am using only one move object i will need getters and setters 
        but if not than i dont need setters """
    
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
