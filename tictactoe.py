# Tic-Tac-Toe game
# Simple console implementation

import random

class TicTacToe:
    def __init__(self):
        # board is a list of 9 cells, indexed 0-8
        self.board = [" "] * 9
        self.current_player = "X"

    def print_board(self):
        b = self.board
        print("\n")
        print(f" {b[0]} | {b[1]} | {b[2]} ")
        print("---+---+---")
        print(f" {b[3]} | {b[4]} | {b[5]} ")
        print("---+---+---")
        print(f" {b[6]} | {b[7]} | {b[8]} ")
        print("\n")

    def make_move(self, position):
        if self.board[position] == " ":
            self.board[position] = self.current_player
            return True
        return False

    def check_winner(self):
        b = self.board
        lines = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6),
        ]
        for a, b1, c in lines:
            if self.board[a] == self.board[b1] == self.board[c] != " ":
                return self.board[a]
        if " " not in self.board:
            return "Draw"
        return None

    def switch_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"

    def play(self):
        print("Welcome to Tic-Tac-Toe!")
        self.print_board()
        while True:
            try:
                pos = int(input(f"Player {self.current_player}, enter position (1-9): ")) - 1
                if pos < 0 or pos > 8:
                    print("Invalid position. Choose 1-9.")
                    continue
                if not self.make_move(pos):
                    print("Cell already taken. Choose another.")
                    continue
            except ValueError:
                print("Please enter a number.")
                continue

            self.print_board()
            result = self.check_winner()
            if result:
                if result == "Draw":
                    print("It's a draw!")
                else:
                    print(f"Player {result} wins!")
                break
            self.switch_player()

if __name__ == "__main__":
    game = TicTacToe()
    game.play()
