from enum import Enum

class GameState(Enum):
    DRAW = "draw"
    WIN = "win"
    STARTED = "started"
    IN_PROGRESS = "in_progress"
