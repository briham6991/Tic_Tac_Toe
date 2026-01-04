"""
Note: Generally games are controlled using a controller class which handles the game flow.
    controllers are sigleton mostly so it will always have only 1 instance. So the game should not be 
    passed directly inside the GameController class rather the controller should create the game object 
    and handle the game flow using its methods cause if game object is passed directly then it would
    be tied to that object only and if we want to create multiple games in future it would be difficult.

"""

from models.game import Game
from models.game_state import GameState

class GameController:

    """All the inputs recieved from the client would be used here to create the game"""
    def create_game(self, board_size, player_list, win_strategies, start_strategy):
        game = Game(board_size, player_list, win_strategies, start_strategy)
        return game
        #NOTE: Done! use GameBuilder class here to complete all the changes

    """These below methods acts as middleman between client and services so no implementation done here"""
    def display_board(self, game):
        print(game.board) # here game is a game object so no need to pass the parameters again
        #NOTE: call method here

    """Get current game status"""
    def get_game_status(self):
        pass
        #FIXME:Do later after! building move function, and checking winning strategy

    def get_player(self):
        pass
        #FIXME:Do later after! building move function, and checking winning strategy

    def undo(self):
        pass
        #FIXME:Do later after! building move function, and checking winning strategy


    def make_move(self, game): #This would call make move in game class.
        game.make_mobe()
        
        #TODO: Complete this first and than change it
        

    def get_winner(self):
        pass
        #TODO: Complete this after implementing move
        


