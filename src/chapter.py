import math

import arcade

from src.room import FURNITURE, free, route
from src.sudoku import Sudoku
from src.ui import CREAM, GREEN, INK, ORANGE, box, label


LINES = {
    "start": "Ой, мне же сегодня на смену!",
    "search": "Так… А где мои рабочие штаны?",
    "bed": "Ещё пять минуточек… Нет, нельзя.",
    "desk": "Домашку я тоже когда-нибудь сделаю.",
    "door": "Без штанов меня вряд ли пустят.",
    "chest": "Зачем я поставила на комод судоку?!",
    "win": "Нашла! Теперь бы ещё кроссовки…",
}


class Chapter:
    def __init__(self):
        self.scene = "room"
        self.sudoku = Sudoku()
        self.room = arcade.load_texture("assets/room.png")
        self.pants = arcade.load_texture("assets/pants.png")
        # Строки листа идут вниз, влево, вправо, вверх.
        self.frames = {}
        directions = [(0, -1), (-1, 0), (1, 0), (0, 1)]
        for row in range(4):
            self.frames[directions[row]] = [
                arcade.load_texture(f"assets/ulyana/{row}_{col}.png")
                for col in range(3)
            ]
        self.x, self.y = 500, 260
        self.facing = (0, -1)
        self.path = []
        self.destination = None
        self.walk_time = 0
        self.line = "start"
        self.timer = 2.4
        self.bubble = label("", 0, 0, 14)
        self.task = label("Глава 1   •   Найди рабочие штаны", 193, 563, 13, CREAM)
        self.menu = label("В меню", 921, 563, 13, CREAM)
        self.win_title = label("Глава 1 пройдена!", 500, 485, 32, CREAM)
        self.reward = label("Рабочие штаны найдены", 500, 200, 21, CREAM)
        self.back = label("В главное меню", 500, 108, 16)
        self.sound = arcade.load_sound(":resources:sounds/coin1.wav")

    def say(self, line):
        self.line = line
        self.timer = 2.6

    def click(self, x, y):
        if self.scene == "done":
            if abs(x - 500) <= 135 and abs(y - 108) <= 30:
                self.scene = "menu"
        elif self.scene == "sudoku":
            if abs(x - 768) <= 118 and abs(y - 78) <= 25:
                self.scene = "room"
            else:
                self.sudoku.click(x, y)
                self.check_win()
        elif self.line != "win":
            if abs(x - 921) <= 58 and abs(y - 563) <= 21:
                self.scene = "menu"
                return
            target = (int((x + 10) // 20) * 20, int((y + 10) // 20) * 20)
            item = None
            for name in FURNITURE:
                left, bottom, right, top, approach = FURNITURE[name]
                if left <= x <= right and bottom <= y <= top:
                    target = approach
                    item = name
                    break
            if not free(*target):
                return
            # При новом клике заканчиваем текущий шаг до узла сетки.
            if self.path:
                start = self.path[-1]
                path = route(start, target)
                path.append(start)
            else:
                start = (self.x, self.y)
                path = route(start, target)
            self.line = None
            self.destination = item
            self.path = path
            if not path:
                self.arrive()

    def arrive(self):
        item = self.destination
        self.destination = None
        self.walk_time = 0
        if item == "chest":
            self.facing = (0, 1)
        elif item == "bed" or item == "plant":
            self.facing = (-1, 0)
        elif item == "desk" or item == "chair":
            self.facing = (1, 0)
        else:
            self.facing = (0, -1)
        if item in LINES:
            self.say(item)

    def check_win(self):
        if self.sudoku.solved:
            arcade.play_sound(self.sound)
            self.scene = "room"
            self.say("win")

    def update(self, delta_time):
        if self.scene != "room":
            return
        if self.line:
            self.timer -= delta_time
            if self.timer <= 0:
                if self.line == "start":
                    self.say("search")
                else:
                    if self.line == "chest":
                        self.scene = "sudoku"
                    elif self.line == "win":
                        self.scene = "done"
                    self.line = None
        if self.path:
            self.walk_time += delta_time
            distance = 220 * delta_time
            while self.path and distance > 0:
                x, y = self.path[-1]
                dx, dy = x - self.x, y - self.y
                length = math.sqrt(dx * dx + dy * dy)
                if abs(dx) > abs(dy):
                    self.facing = (1 if dx > 0 else -1, 0)
                else:
                    self.facing = (0, 1 if dy > 0 else -1)
                if length <= distance:
                    self.x, self.y = x, y
                    distance -= length
                    self.path.remove((x, y))
                else:
                    self.x += distance * dx / length
                    self.y += distance * dy / length
                    distance = 0
            if not self.path:
                self.arrive()

    def draw(self):
        if self.scene == "sudoku":
            self.sudoku.draw()
        elif self.scene == "done":
            self.win_title.draw()
            arcade.draw_texture_rect(self.pants, arcade.rect.XYWH(500, 324, 196, 196))
            self.reward.draw()
            box(500, 108, 270, 60, ORANGE)
            self.back.draw()
        else:
            arcade.draw_texture_rect(self.room, arcade.rect.XYWH(500, 300, 1000, 600))
            box(193, 563, 346, 42, GREEN)
            self.task.draw()
            box(921, 563, 116, 42, GREEN)
            self.menu.draw()
            frame = 1
            if self.path:
                x, y = self.path[0]
                arcade.draw_circle_outline(x, y, 10, CREAM, 3)
                frame = (0, 1, 2, 1)[int(self.walk_time * 10) % 4]
            arcade.draw_texture_rect(
                self.frames[self.facing][frame],
                arcade.rect.XYWH(self.x, self.y + 49, 104, 104)
            )
            if self.line:
                x = max(230, min(770, self.x))
                y = self.y + 137
                box(x, y, 444, 56, INK)
                box(x, y, 438, 50, CREAM)
                for i in range(3):
                    box(self.x, y - 26 - i * 5, 20 - i * 6, 6, CREAM)
                self.bubble.x = x
                self.bubble.y = y
                self.bubble.text = LINES[self.line]
                self.bubble.draw()
