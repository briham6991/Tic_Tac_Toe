
class PlayerException(Exception):
    
    def __init__(self, message):
        super().__init__()
        self.__message = message

    @property    
    def message(self):
        return self.__message

    


    

