from models.game import Game
from models.game_state import GameState
from models.player_type import PlayerType
from models.player import Player

from exceptions.player_exceptions import PlayerException

#TODO: Complete builder class today. implement all the methods and validations to be done
class GameBuilder:

        # self.__board = Board(board_size) # This is already initialised in board
        # self.__player_list = player_list
        # self.__winning_strategies = winning_strategies
        # self.__starting_strategies = starting_strategies
        # # self.__bot_playing_strategy = bot_playing_strategies NOTE: for now not taking from the users
        # self.__list_of_moves = list() #: SEE This and cell list how to implement them
        # self.__winner = None
        # self.__game_status = GameState.STARTED
        # self.__current_player = None

    def __init__(self):
        self.__board_size = None
        self.__player_list = None
        self.__winning_strategies = None
        self.__starting_strategies = None
        self.__list_of_moves = list()
        self.__winner = None
        self.__game_status = GameState.STARTED # This is default not to be set
        self.__current_player_index = None


    def set_board_size(self, board_size):
        self.__board_size = board_size
        return self
    
    
    def __validate(self): #NOTE: put everything combined to check for sizes
        # Add validation logic here
        if self.__board_size is None or self.__board_size <= 3: #NOTE: minimum board size is 3
            raise ValueError("Board size must be set")
        if self.__player_list is None or len(self.__player_list) < 2:
            raise ValueError("At least two players are required")
        if self.__winning_strategies is None:
            raise ValueError("Winning strategies must be set")
        if self.__starting_strategies is None:
            raise ValueError("Starting strategies must be set")
        
    def set_player_list(self, list_of_players):
        self.__player_list = list_of_players
        return self
    
    def set_winning_strategies(self, win_strategy):
        self.__winning_strategies = win_strategy
        return self

    def set_starting_strategies(self, start_strategy): # NOTE: This would be a single object
        self.__starting_strategies = start_strategy
        return self
    

    def validate_bot_players(self): #NOTE: This cleared some concepts of Inheritance
        bot_count = 0
        for player in self.__player_list:
            if player.player_type == PlayerType.BOT: # Checking for bot type
                bot_count+=1
            
            if bot_count>1:
                raise PlayerException("More than one bot present in game") 
            
    #TODO: Check if this method is correct            
    #TODO: Use the PlayerException class to deal with AI player exception

            
    def validate_AI_players(self): #NOTE: This cleared some concepts of Inheritance
        ai_count = 0
        for player in self.__player_list:
            if player.player_type == PlayerType.AI: # Checking for bot type
                bot_count+=1
            
            if bot_count>1:
                raise PlayerException("More than one AI present in game")
            
    #TODO: Later merge both validate_AI_players and validate_bot_players into one method with parameters

    def build(self):
        self.__validate()
        self.validate_bot_players()
        self.validate_AI_players()

        """ Below mentioned attributes are provided externally hence included in GameBuilder. 
            The internal part and its implementation is done in the Game class itself """
        
        game = Game(
            board_size=self.__board_size,
            player_list=self.__player_list,
            winning_strategies=self.__winning_strategies,
            starting_strategies=self.__starting_strategies
        )
        return game
   



    

    

