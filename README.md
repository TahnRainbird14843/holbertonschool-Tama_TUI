
## Current Usage
run main.py using "python3 main.py"
It will display the starting chess board position, capital letters are for white, lowercase for black
Use standard chess notation inputs to move pawns, for instance, if one wants to move the e pawn
first select it with e2\n then move it up two spaces with e4\n. The game now supports all pieces
and will only accept mostly legal moves/captures

## Current Limitations
Castling, En passant, pawn promotion, legal king moves/check, checkmate and not supported yet


[<img src="https://holbertonschool.com.au/wp-content/uploads/2023/02/Holberton-School.png">](https://holbertonschool.com.au/)

# Python - Chess With Curses 🐚                 
This is an independant project in Python which aims to implement Chess using Pythons Curses module for display. This project was undertaken as part of the Holberton School curriculum. 

## Project File Table 📁
The following files are included in this project:

| File                                          | Description                                  |
| --------------------------------------------- | -------------------------------------------- |
| [main.py](./main.py) | Runs the game loop.                                  |
| [game.py](./game.py)                          | Contains classes GameState and RenderBoard, which manage where the pieces are located, and displays them with curses. It also manages player inputs.                     |
| [pieces.py](./pieces.py)                          | Contains classes Player and Piece, and subclasses of Piece: Pawn, Knight, Bishop, Rook, Queen, King. Manages player rights such as castling and legal piece moves. |
| [helpers.py](./helpers.py)      | Additional helper functions used to manage piece coordinates more neatly |
## Run

$/python3 main.py

## Current Limitations
The game does not scan for checks, and force the player to only make moves which do not leave themselves in check. As such, there is also no checkmate. Instead the game ends when
the opponents king is captured. The game also automatically promotes pawns on the final rank to queens.
