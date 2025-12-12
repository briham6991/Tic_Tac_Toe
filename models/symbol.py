class Symbol:

    def __init__(self, symbol_char):
        self.__symbol_char = symbol_char

    @property
    def symbol_char(self):
        return self.__symbol_char
    
    @symbol_char.setter
    def symbol_char(self, symbol_char):
        self.__symbol_char = symbol_char
    