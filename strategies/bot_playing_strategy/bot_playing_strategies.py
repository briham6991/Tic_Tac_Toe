from abc import ABC, abstractmethod

class BotPlayingStrategies(ABC):

    @abstractmethod
    def bot_play(self):
        pass