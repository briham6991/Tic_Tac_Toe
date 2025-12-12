from cell_state import CellState

class Cell:
    def __init__(self, row, col):
        self.__row = row
        self.__col = col
        self.__cell_status = CellState.EMPTY # It has different types but as per plan not extra attributes of types hence it is not inherited
        # NOTE: Check what would be the cell type of this cell in the beginning?


        