from cell_state import CellState

class Cell:
    def __init__(self, row, col):
        self.__row = row
        self.__col = col
        self.__cell_status = CellState.EMPTY # It has different types but as per plan not extra attributes of types hence it is not inherited
        # NOTE: Check what would be the cell type of this cell in the beginning?


    """Made by AI check if required or not"""
    # def change_cell_state(self, new_state): 
    #     if not isinstance(new_state, CellState):
    #         self.__cell_status = new_state

    @property
    def row(self):
        return self.__row
    
    @property
    def col(self):
        return self.__col
    
    @property
    def cell_status(self): 
        return self.__cell_status

    @cell_status.setter
    def cell_status(self, cell_state):
        if not isinstance(cell_state, CellState): #Check when to use isinstance
            raise ValueError("Invalid cell state provided")
        self.__cell_status = cell_state 
        