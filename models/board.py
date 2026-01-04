from cell import Cell
from cell import CellState

class Board:

    def __init__(self, size):
        self.__size = size
        # self.__list_of_cells = [[' ' for _ in range(size)] for _ in range(sizfor e)] # implement it yourself
        # self.__board = self.__inialize_board()
        self.__board = [[Cell(i,j) for j in range(self.__size)] for i in range(self.__size)]
        #FLOw:
        """
            1. [    ]inside this list loop will run 
            2. the loop inside list would generate Cell(0,0), Cell(0,1), Cell(0,2) 
                in the first iteration if size is 3
            3. 2nd iteration --> [Cell(1,0), Cell(1,1), Cell(1,2)]
            4. 3rd iteration --> [Cell(2,0), Cell(2,1), Cell(2,2)]
            --> And as comprehension generates a list at the last so final output will be:

                [
                    [Cell(0,0), Cell(0,1), Cell(0,2)], 
                    [Cell(1,0), Cell(1,1), Cell(1,2)], 
                    [Cell(2,0), Cell(2,1), Cell(2,2)]
                ]
        """
        # self.__board = 
        #NOTE: Instead of list_of_cells Naman has used board for this and initialized it

    @property
    def size(self):
        return self.__size  
    
    @size.setter
    def size(self, size):
        self.__size = size

    @property
    def board(self):
        return self.__board

    @property
    def list_of_cells(self):
        return self.__list_of_cells
    
    # def __inialize_board(self):
    #     """This assigns a cell to every grid that exists in the board. which could be referred by cell"""
    #     for i in range(self.__size):
    #         for j in range(self.__size):
                
                # self.__board[i][j] = Cell(i, j)


    def display_board(self):
        #TODO: Beautify the representation 
        for i in range(self.__size):
            for j in range(self.__size):
                print(f"index: i={i}, j={j}, --> object: {self.__board[i][j]}")
                

    def display_single_cell(self, x=None, y=None):
        if x is None or y is None:
            raise ValueError("Cell coordinates not provided")

        if (x<0 or x> self.__size-1) or (y<0 or y>self.__size-1):
            raise ValueError("Out of bound coordinates for cell is called")
        
        print(f"this is cell object: {self.__board[x][y]}")
        print(f"type: {type(self.__board[x][y])}")
        print(f"cell object at this location object: {self.__board[x][y].__dict__}")

    




    # def display_board(self):
    #     for i in range(self.__size):
    #         for j in range(self.__size):
    #             # print(f"|{self.__list_of_cells[i][j]}")
    #             if self.__board[i][j].
                

    
    #NOTE: Set not needed for list of cells as of now
    
    # @list_of_cells.setter
    # def list_of_cells(self, list_of_cells):
    #     self.__list_of_cells = list_of_cells

if __name__=="__main__":
    board= Board(3)
    board.display_board()
    
    # print a specific cell and see what all things does it have

    x, y = map(int, (input("Enter x and y coordinates of the cell to be dispayed: ")).split(","))
    board.display_single_cell(x,y)
