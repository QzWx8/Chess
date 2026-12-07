from abc import ABC, abstractmethod
from tkinter import *

class Game:
    def __init__(self):
        self.board = [[None] * 5 + [Rook('white', (5, 0))] + [Knight('white', (6, 0))] + [King('white', (7, 0))]] + [[None] * 8] * 8
        self.circles = []
        self.pieces = []
        self.show()
        self.selected = False
        canvas.bind("<Button-1>", self.on_click)

    @staticmethod
    def cords(evt):
        return evt.x // sq_size, evt.y // sq_size

    def on_click(self, evt):
        if not self.selected:
            self.first_click(evt)
        else:
            self.second_click(self.selected, evt)

    def first_click(self, evt):
        x, y = self.cords(evt)
        piece = self.board[y][x]
        print(piece)
        if not isinstance(piece, Piece):
            return
        moves = piece.get_moves()
        self.selected = evt
        for move in moves:
            self.circles.append(canvas.create_oval((move[0] + 0.4) * sq_size, (move[1] + 0.4) * sq_size,
                                                   (move[0] + 0.6) * sq_size, (move[1] + 0.6) * sq_size,
                                                   fill='light green'))

    def second_click(self, first, second):
        for circle in self.circles:
            canvas.delete(circle)
        self.selected = False
        cord1 = self.cords(first)
        piece = self.board[cord1[1]][cord1[0]]
        cord2 = self.cords(second)
        if cord2 in piece.get_moves():
            self.move_piece(cord1, cord2)
            self.show()

    def move_piece(self, cord1, cord2):
        print(*cord1, '\n', *cord2)
        print(self.board[cord1[1]][cord1[0]], 'checking')
        self.board[cord2[1]][cord2[0]] = self.board[cord1[1]][cord1[0]]
        self.board[cord2[1]][cord2[0]].cords = tuple(cord2)
        self.board[cord1[1]][cord1[0]] = None
        print(self.board[cord2[1]][cord2[0]].cords)

    def show(self):
        for piece in self.pieces:
            canvas.delete(piece)
        for line in self.board:
            for square in line:
                if isinstance(square, Piece):
                    self.pieces.append(canvas.create_text(*map(lambda x: (x + 0.5) * sq_size, square.cords),
                                                          text=square.shape, fill=square.color,
                                                          font=('New Times Roman', int(sq_size * 0.70))))

class Piece(ABC):
    def __init__(self, color, cords, shape):
        self.color = color
        self.cords = cords
        self.shape = shape

    def __str__(self):
        return self.shape + self.color

    @abstractmethod
    def get_moves(self) -> list[tuple]:
        pass

class King(Piece):
    def __init__(self, color, cords):
        super().__init__(color, cords, '♚')

    def get_moves(self) -> list[tuple]:
        res = []
        for x in range(-1, 2):
            if not 0 <= self.cords[0] + x <= 7:
                continue
            for y in range(-1, 2):
                if not 0 <= self.cords[1] + y <= 7:
                    continue
                if not (x == 0 and y == 0):
                    res.append((self.cords[0] + x, self.cords[1] + y))
        print(res, 'res')
        return res

class Knight(Piece):
    def __init__(self, color, cords):
        super().__init__(color, cords, '♞')

    def get_moves(self) -> list[tuple]:
        res = []
        if self.cords[0] + 2 < 8:
            if self.cords[1] + 1 < 8:
                res.append((self.cords[0] + 2, self.cords[1] + 1))
            if self.cords[1] - 1 > -1:
                res.append((self.cords[0] + 2, self.cords[1] - 1))
        if self.cords[0] - 2 > -1:
            if self.cords[1] + 1 < 8:
                res.append((self.cords[0] - 2, self.cords[1] + 1))
            if self.cords[1] - 1 > -1:
                res.append((self.cords[0] - 2, self.cords[1] - 1))
        if self.cords[1] + 2 < 8:
            if self.cords[0] + 1 < 8:
                res.append((self.cords[0] + 1, self.cords[1] + 2))
            if self.cords[0] - 1 > -1:
                res.append((self.cords[0] - 1, self.cords[1] + 2))
        if self.cords[1] - 2 > -1:
            if self.cords[0] + 1 < 8:
                res.append((self.cords[0] + 1, self.cords[1] - 2))
            if self.cords[0] - 1 > -1:
                res.append((self.cords[0] - 1, self.cords[1] - 2))
        print(res)
        return res

class Rook(Piece):
    def __init__(self, color, cords):
        super().__init__(color, cords, '♜')

    def get_moves(self) -> list[tuple]:
        res = []
        for i in range(8):
            if i != self.cords[0]:
                res.append((i, self.cords[1]))
            if i != self.cords[1]:
                res.append((self.cords[0], i))
        return res

tk = Tk()
tk.title("Chess")
tk.wm_attributes("-topmost", 1)
tk.resizable(False, False)
tk.wm_protocol("WM_DELETE_WINDOW", tk.destroy)

sq_size = 75
canvas = Canvas(tk, width=sq_size * 8, height=sq_size * 8)
for y in range(8):
    for x in range(8):
        canvas.create_rectangle(x * sq_size, y * sq_size, (x + 1) * sq_size, (y + 1) * sq_size,
                                fill='brown' if (x + y) % 2 == 0 else 'grey22')
    canvas.create_text(0.1 * sq_size, (y + 0.1) * sq_size, text=y)
    canvas.create_text((y + 0.1) * sq_size, 0.1 * sq_size, text=y)
canvas.pack()

game = Game()

tk.mainloop()
