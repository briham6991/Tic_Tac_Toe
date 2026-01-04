from abc import ABC, abstractmethod

class StartingStrategies(ABC):

    @abstractmethod
    def select_start_player(self): # These two are provided so that the game could start. moves is not required here
        pass

    
