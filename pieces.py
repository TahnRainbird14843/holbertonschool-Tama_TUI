from helpers import *

"""
This script contains the player and piece classes.

The player class manages the owned pieces, and the castling
and en passant rights.

The Piece class is abstract and determines shared traits for 
all of the piece subclasses. Each piece tracks its direction
based on which player it is owned by, its position, 
and special pieces track additional information.
"""


class Player:
    """
    The player class owns pieces, and is split into the two
    chess players. Each player manages their own castling rights, and
    tracks the square the opponent can capture by en passant if it exists
    """
    def __init__(self, player, pieces, q_castle=True, k_castle=True, en_passant=None):
        self.player = player
        self.owned_pieces = pieces
        self.q_castle = q_castle
        self.k_castle = k_castle
        self.en_passant = en_passant
    
    @property
    def owned_pieces(self):
        return self.__owned_pieces

    @owned_pieces.setter
    def owned_pieces(self, pieces):
        self.__owned_pieces = pieces
    
    @property
    def player(self):
        return (self.__player)

    @player.setter
    def player(self, player):
        self.validate_player("Player - player", player)
        self.__player = player

    @property
    def k_castle(self):
        return self.__k_castle

    @k_castle.setter
    def k_castle(self, k_castle):
        self.__k_castle = k_castle

    @property
    def q_castle(self):
        return self.__q_castle

    @q_castle.setter
    def q_castle(self, q_castle):
        self.__q_castle = q_castle

    @property
    def en_passant(self):
        return self.__en_passant

    @en_passant.setter
    def en_passant(self, en_passant):
        self.__en_passant = en_passant

    def validate_player(self, name, value):
        if (value != 1 and value != -1):
            raise TypeError("{} must be in [1, -1]".format(name))

    def piece_pos_list(self):
        return [piece.position for piece in self.owned_pieces]
    
    def get_piece_at_position(self, position):
        """return the piece object that has its position at given coordinates"""
        found_piece = None
        for piece in self.owned_pieces:
            if (piece.position[0] == position[0] and piece.position[1] == position[1]):
                found_piece = piece
        return found_piece

    def update_castling_rights(self, piece):
        """update castling rights for the player after king or rook is moved"""
        if isinstance(piece, King):
            self.q_castle = False
            self.k_castle = False
        elif isinstance(piece, Rook):
            if (piece.position[1] == 0):
                self.q_castle = False
            else:
                self.k_castle = False

    def update_en_passant(self, piece, start, end, is_curr):
        """update en passant rights based on if they are the current player,
        and if they have made a pawn move which opens en passant for the opponent"""
        if isinstance(piece, Pawn) and (abs(start[0] - end[0])) == 2 and is_curr == True:
            self.en_passant = add_tuple(start, (-self.player, 0))
        else:
            self.en_passant = None



class Piece:
    """
    The Piece class encompasses all the different pieces
    which can be owned by a player, it implements a shared position
    and requires each piece to have a method to find its valid moves

    Uses 1 to indicate white player and -1 to indicate black player
        This is so that the pawns get their direction specified inherently
        by their color
    """
    def __init__(self, position, direction=1):
        self.position = position
        self.direction = direction
    
    @property
    def position(self):
        return self.__position
    
    @position.setter
    def position(self, position):
        if (not self.validate_position(position)):
            raise ValueError("starting position must be a length 2 tuple of",
                            "integers that fits on the chess grid")
        self.__position = position

    @property
    def direction(self):
        return self.__direction

    @direction.setter
    def direction(self, direction):
        self.validate_direction(direction)
        self.__direction = direction

    def validate_direction(self, direction):
        if (direction not in [1, -1]):
            raise ValueError("direction of pawn must be either 1 or -1 depending on which player it is owned by")
    
    def validate_position(self, position):
        return (type(position) is tuple and len(position) == 2 and
                0 <= position[0] < 8 and 0 <= position[1] < 8)

    def get_valid_moves(self, hero, opponent):
        """must be implemented in each subclass"""
        raise Exception("get_valid_moves needs to be implemented in each subclass")

    def update_position(self, new_position):
        """must be implemented in each subclass"""
        raise Exception("update_position needs to be implemented in each subclass")
    
    def validate_boolean(self, name, boolean):
        if (type(boolean) is not bool):
            raise TypeError("{} must be a boolean".format(name))


class Pawn(Piece):
    """
    The Pawn can move one square forward, one square forward diagonally if it is a capture
    (including en passant) or two squares forward if it has not moved previously
    """
    def __init__(self, position, has_moved=False, direction=1):
        super().__init__(position, direction)
        self.has_moved = has_moved
        self.en_passant_squares = None

    @property
    def has_moved(self):
        return self.__has_moved
    
    @has_moved.setter
    def has_moved(self, has_moved):
        super().validate_boolean("pawn - has_moved", has_moved)
        self.__has_moved = has_moved

    def get_valid_moves(self, hero, opponent):
        """get the valid moves for this piece"""
        valid_moves = []
        check_move = add_tuple(self.position, (- self.direction * 1, 0))
        if (super().validate_position(check_move) and hero.get_piece_at_position(check_move)
                is None and opponent.get_piece_at_position(check_move) is None):
            valid_moves.append((check_move))
            check_move = add_tuple(self.position, (- self.direction * 2, 0))
            if (super().validate_position(check_move) and hero.get_piece_at_position(check_move)
                    is None and opponent.get_piece_at_position(check_move) is None and not self.has_moved):
                valid_moves.append((check_move))
        captures = [scale_tuple(- self.direction, (1, 1)), scale_tuple(- self.direction, (1, -1))]
        for move in captures:
            check_move = add_tuple(self.position, move)
            if (opponent.get_piece_at_position(check_move) is not None or (
                opponent.en_passant is not None and opponent.en_passant == check_move
            )):
                valid_moves.append(check_move)

        return(valid_moves)

    def update_position(self, new_position):
        """update piece position"""
        self.__init__(new_position, has_moved=True, direction = super().direction)


class Rook(Piece):
    """
    The rook can moved orthogonally until it reaches a piece in each direction
    """
    def __init__(self, position, direction):
        super().__init__(position, direction)
    
    def get_valid_moves(self, hero, opponent):
        """get the valid moves for this piece"""
        move_directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        valid_moves = []
        for direction in move_directions:
            check_move = add_tuple(direction, self.position)
            while (super().validate_position(check_move) and hero.get_piece_at_position(check_move) 
            is None and opponent.get_piece_at_position(check_move) is None):
                valid_moves.append((check_move))
                check_move = add_tuple(direction, check_move)
            if (opponent.get_piece_at_position is not None):
                valid_moves.append((check_move))
        return valid_moves
    
    def update_position(self, new_position):
        self.__init__(new_position, super().direction)



class Knight(Piece):
    """
    the knight can move in L-shapes in any of the possible directions, and can jump pieces
    """
    def __init__(self, position, direction):
        super().__init__(position, direction)
    
    def get_valid_moves(self, hero, opponent):
        """get the valid moves for this piece"""
        move_directions = [(1, 2), (2, 1), (-1, 2), (2, -1), (1, -2), (-2, 1), (-1, -2), (-2, -1)]
        valid_moves = []
        for direction in move_directions:
            check_move = add_tuple(direction, self.position)
            if (super().validate_position(check_move) and hero.get_piece_at_position(check_move)
            is None):
                valid_moves.append((check_move))
        return valid_moves
    
    def update_position(self, new_position):
        self.__init__(new_position, super().direction)


class Bishop(Piece):
    """
    The bishop can move diagonally in any direction until it meets a piece
    """
    def __init__(self, position, direction):
        super().__init__(position, direction)
    
    def get_valid_moves(self, hero, opponent):
        """get the valid moves for this piece"""
        move_directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        valid_moves = []
        for direction in move_directions:
            check_move = add_tuple(direction, self.position)
            while (super().validate_position(check_move) and hero.get_piece_at_position(check_move)
            is None and opponent.get_piece_at_position(check_move) is None):
                valid_moves.append((check_move))
                check_move = add_tuple(direction, check_move)
            if (opponent.get_piece_at_position(check_move) is not None):
                valid_moves.append((check_move))
        return valid_moves
    
    def update_position(self, new_position):
        self.__init__(new_position, super().direction)


class King(Piece):
    """
    The king can move 1 square in any direction (diagonally or orthogonally) with the option
    of castling if the king and the rook on the correponding side has not moved"""
    def __init__(self, position, direction):
        super().__init__(position, direction)

    def get_valid_moves(self, hero, opponent):
        """get the valid moves for this piece"""
        move_directions = [(1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1)]
        valid_moves = []
        for direction in move_directions:
            check_move = add_tuple(direction, self.position)
            if (super().validate_position(check_move) and hero.get_piece_at_position(check_move)
            is None):
                valid_moves.append((check_move))

        """check ability to castle king-side"""
        if hero.k_castle:
            for i in range(1, 3):
                if (opponent.get_piece_at_position(add_tuple(self.position, (0, i)))
                        and hero.get_piece_at_position(add_tuple(self.position, (0, i)))):
                    return valid_moves
                else:
                    valid_moves.append(add_tuple(self.position, (0, 2)))

        """check ability to castle queen-side"""
        if hero.q_castle:
            for i in range(1, 4):
                if (opponent.get_piece_at_position(add_tuple(self.position, (0, -i)))
                        and hero.get_piece_at_position(add_tuple(self.position, (0, -i)))):
                    return valid_moves
                else:
                    valid_moves.append(add_tuple(self.position, (0, -2)))
                
        return valid_moves
    
    def update_position(self, new_position):
        self.__init__(new_position, super().direction)


class Queen(Piece):
    """
    the queen can move as a bishop or a rook
    """
    def __init__(self, position, direction):
        super().__init__(position, direction)

    def get_valid_moves(self, hero, opponent):
        """get the valid moves for this piece"""
        move_directions = [(1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1), (0, 1)]
        valid_moves = []
        for direction in move_directions:
            check_move = add_tuple(direction, self.position)
            while (super().validate_position(check_move) and hero.get_piece_at_position(check_move) is None
            and opponent.get_piece_at_position(check_move) is None):
                valid_moves.append((check_move))
                check_move = add_tuple(direction, check_move)
            if (opponent.get_piece_at_position(check_move) is not None):
                valid_moves.append((check_move))
        return valid_moves
    
    def update_position(self, new_position):
        self.__init__(new_position, super().direction)
