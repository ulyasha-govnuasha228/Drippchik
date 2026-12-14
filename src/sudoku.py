import arcade

from src.ui import CREAM, GREEN, INK, ORANGE, YELLOW, box, label


SOLUTION = ["1234", "3412", "2143", "4321"]
GAPS = [(0, 0), (1, 3), (2, 2), (3, 1)]
LEFT = 52
TOP = 540
CELL = 120
BLUE = (40, 97, 158)
BUTTONS = [(704, 332), (832, 332), (704, 242), (832, 242)]


class Sudoku:
    def __init__(self):
        self.board = [[int(n) for n in row] for row in SOLUTION]
        for r, c in GAPS:
            self.board[r][c] = 0
        self.selected = GAPS[0]
        self.solved = False
        self.labels = [
            label("Замок комода", 768, 523, 26, CREAM),
            label("В каждой строке, столбце", 768, 464, 14, CREAM),
            label("и квадрате 2×2 нужны цифры", 768, 438, 14, CREAM),
            label("от 1 до 4 без повторов.", 768, 412, 14, CREAM),
            label("В комнату", 768, 78, 15),
        ]
        for n in range(4):
            x, y = BUTTONS[n]
            self.labels.append(label(str(n + 1), x, y, 26))
        self.digits = []
        for r in range(4):
            row = []
            for c in range(4):
                color = BLUE if (r, c) in GAPS else INK
                row.append(label("", LEFT + CELL * c + 60, TOP - CELL * r - 60, 38, color))
            self.digits.append(row)

    def enter(self, number):
        r, c = self.selected
        self.board[r][c] = number
        if number != int(SOLUTION[r][c]):
            return
        for y, x in GAPS:
            if self.board[y][x] != int(SOLUTION[y][x]):
                self.selected = (y, x)
                return
        self.solved = True

    def click(self, x, y):
        r = int((TOP - y) // CELL)
        c = int((x - LEFT) // CELL)
        if (r, c) in GAPS:
            self.selected = (r, c)
        for n in range(4):
            bx, by = BUTTONS[n]
            if abs(x - bx) <= 56 and abs(y - by) <= 37:
                self.enter(n + 1)

    def key(self, key):
        keys = [arcade.key.KEY_1, arcade.key.KEY_2, arcade.key.KEY_3, arcade.key.KEY_4]
        for i in range(4):
            if key == keys[i]:
                self.enter(i + 1)
        if key == arcade.key.BACKSPACE or key == arcade.key.DELETE:
            self.enter(0)

    def draw(self):
        box(292, 300, 490, 490, INK)
        for r in range(4):
            for c in range(4):
                value = self.board[r][c]
                color = CREAM if (r, c) in GAPS else (220, 229, 210)
                if self.selected == (r, c):
                    color = YELLOW
                if value and value != int(SOLUTION[r][c]):
                    color = (255, 161, 139)
                x, y = LEFT + c * CELL + 60, TOP - r * CELL - 60
                box(x, y, CELL - 2, CELL - 2, color)
                if self.selected == (r, c):
                    arcade.draw_rect_outline(arcade.rect.XYWH(x, y, 110, 110), GREEN, 4)
                if value:
                    digit = self.digits[r][c]
                    digit.text = str(value)
                    digit.draw()
        box(292, 300, 6, 480, INK)
        box(292, 300, 480, 6, INK)
        for x, y in BUTTONS:
            box(x, y, 112, 74, CREAM)
        box(768, 78, 236, 50, ORANGE)
        for text in self.labels:
            text.draw()
