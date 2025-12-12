class Board:

    def __init__(self, size):
        self.__size = size
        self.__list_of_cells = [[' ' for _ in range(size)] for _ in range(size)] # implement it yourself
        #NOTE: Instead of list_of_cells Naman has used board for this and initialized it

    @property
    def size(self):
        return self.__size  
    
    @size.setter
    def size(self, size):
        self.__size = size

    @property
    def list_of_cells(self):
        return self.__list_of_cells
    
    #NOTE: Set not needed for list of cells as of now
    
    # @list_of_cells.setter
    # def list_of_cells(self, list_of_cells):
    #     self.__list_of_cells = list_of_cells

        