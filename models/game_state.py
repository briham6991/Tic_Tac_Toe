from enum import Enum

class GameState(Enum):
    ONGOING = "ongoing"
    DRAW = "draw"
    WIN = "win"
    STARTED = "started"
    ENDED = "ended"