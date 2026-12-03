from pieces import *
from game import *

"""
This is the game loop.
"""


if __name__ == "__main__":
    """initialise game state and pieces for each player"""
    game = GameState()
    (white_pieces, black_pieces) = game.init_game()
    white_player = Player(1, white_pieces)
    black_player = Player(-1, black_pieces)

    game_running = True

    """initialise curses and render the board"""
    board = wrapper(RenderBoard)
    board.render_base()
    board.render_pieces(game.game_state)

    """automaatical have white start"""
    curr_player = white_player
    opp_player = black_player

    """start game loop"""
    while (game_running):
        """get player input for which piece to move"""
        piece_pos = game.get_piece_input(curr_player, board)
        piece_to_move = game.get_piece_at_pos(curr_player, piece_pos)
        move_pos, captured_piece, capture_pos = game.get_move_input(piece_to_move, curr_player, opp_player)

        """get player input for where they want to move the selected piece"""
        piece_to_move.update_position(move_pos)
        
        """check if the player has castled or moved the king or rooks
        and update castling rights"""
        curr_player.update_castling_rights(piece_to_move)

        """check if the current player has opened en passant for the opponent on their turn"""
        curr_player.update_en_passant(piece_to_move, piece_pos, move_pos, is_curr=True)

        """update the opposition player to remove the current players en passant rights"""
        opp_player.update_en_passant(piece_to_move, piece_pos, move_pos, is_curr=False)

        """lose the game if the King is captured"""
        if isinstance(captured_piece, King):
            break

        """remove a piece that was captured from the players inventory"""
        elif (captured_piece is not None):
            opp_player.owned_pieces.remove(captured_piece)
            del captured_piece

        """update game state and render new piece positions"""
        game.update_game_state(curr_player, piece_to_move, piece_pos, move_pos, capture_pos)
        board.render_pieces(game.game_state)

        """switch players"""
        tmp = curr_player
        curr_player = opp_player
        opp_player = tmp

    """when the loop is broken due to king capture, the current player wins"""
    if curr_player.player == 1:
        print("White Wins!")
    else:
        print("Black Wins!")
