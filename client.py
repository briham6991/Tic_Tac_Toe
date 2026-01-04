
#TODO: Dont use much of your backend logic here let controller handle that

# start game using controller
# get game requirements from user using client: board size, player_lists this will be required from user to start the game
# initialize game using controller
# print board
# get user whose chance it is
# make move:
    #if undo --> revert changes and move to previous player
    #else: 
        #if human --> get input from user using client
        #if bot --> use bot playing strategy to make move
# check for the game status after every move
# when the game ends check for whether it was win or draw and accordingly
# declare winner or draw at the end 

# NOTE: Very Important--> Never rely on the fact that client's validation is enough for you, being \
# a backend engineer test every validation and logic at backend
from models.game_state import GameState
from controllers.game_controller import GameController
from strategies.winning_strategy.winning_strategy_factory import FactoryWinningStrategy
from strategies.starting_strategy.factory_start_strategy import FactoryStartStrategy


def main():

    board_size = int(input("Enter the board size: "))
    print(f"Board of size {board_size} will be created.")

    player_count = int(input("Enter number of players: "))
    players = []

    for i in range(player_count): # 
        name = input(f"Enter name of {i+1} player: ")
        symbol = input(f"Enter symbol of {i+1} player: ")
        players.append((name,symbol))

    win_options = {
                    1: "ROW",
                    2: "COL",
                    3: "DIAG",
                    4: "ALL",
                   }
    
    #NOTE: Show winning strategy options to user

    print(f"Winning strategies options: {win_options}")

    win_selected_options = int(input("Enter index of winning strategies to use: "))
        
    try:
        win_strategies = FactoryWinningStrategy.get_winning_strategies(win_options[win_selected_options])
    except KeyError:
        raise ValueError(f"Invalid option selected from input. selection: {win_selected_options}")
    except Exception as e:
        raise ValueError(f"Some error occured while selecting winning strategies: {e}")

    start_options = {
                    1: "RANDOM",
                    2: "FIFO",
                }
    
    print(f"Starting strategy options: {start_options}")
    start_selected_option = int(input("Enter starting strategy required: "))

    try:
        start_strategy = FactoryStartStrategy.get_start_strategy(start_options[start_selected_option])
    except KeyError:
        raise ValueError(f"Invalid option selected from input. selection: {start_selected_option}")
    except Exception as e:
        raise ValueError(f"Some error occured while selecting starting strategy: {e}")
    


    game_controller = GameController()
    game = game_controller.create_game(board_size, players, win_strategies, start_strategy) # This would return a game object
    game_controller.display_board(game) # NOTE: For testing only. would delete it
    #TODO: Check if access specifier can be checked here. like direct game.__game_status
    
    while game_controller.get_game_status(game) == GameState.STARTED or game_controller.get_game_status(game) == GameState.IN_PROGRESS:
        game_controller.display_board(game) # in game --> display_board()
        
        undo = input("Undo last move?").lower()
        if undo == "y": # This is global so anyone can press it.
            game_controller.undo(game)
        #TODO: Should i be giving options in this case to avoid typos, \
        # or take 'y' or 'n' as input?
        else:
            game_controller.get_player(game) # will provide player
            game_controller.make_move(game) # Current player of the game will make the move
    
    if game_controller.get_game_status(game) == GameState.WIN:
        winner = game_controller.get_winner(game)
        print(f"Game Over! Winner is {winner.name} with symbol {winner.symbol}")

    print(f"Game Over! Game is a draw.")



if __name__ == "__main__":
    main()

    #NOTE: IMPORTANT: Never think of the image that you know would appear as it it in when you are coding. \
    # This is the case of you imagening how a TTT board looks to you 

    

    

    

    

    
        


