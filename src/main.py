import arcade


from src.chapter import Chapter
from src.ui import CREAM, GREEN, INK, ORANGE, YELLOW


BUTTON_X = 245
BUTTON_WIDTH = 330
BUTTON_HEIGHT = 64


class MainMenu(arcade.Window):
    def __init__(self):
        super().__init__(1000, 600, "Drippchik")
        self.background_color = GREEN
        self.menu_background = arcade.load_texture("assets/menu.png")
        self.buttons = []
        self.add_button("Новая игра", 300, self.new_game)
        self.add_button("Настройки", 216, self.settings)
        self.add_button("Обучение", 132, self.tutorial)
        self.hovered = None
        self.chapter = None

    def add_button(self, label, y, action):
        text = arcade.Text(label, BUTTON_X, y, INK, 19, bold=True,
                           anchor_x="center", anchor_y="center")
        self.buttons.append((y, text, action))

    def button_at(self, x, y):
        if BUTTON_X - BUTTON_WIDTH / 2 <= x <= BUTTON_X + BUTTON_WIDTH / 2:
            for center, text, action in self.buttons:
                if center - BUTTON_HEIGHT / 2 <= y <= center + BUTTON_HEIGHT / 2:
                    return action
        return None

    def on_mouse_motion(self, x, y, dx, dy):
        if self.chapter is None:
            self.hovered = self.button_at(x, y)

    def on_mouse_press(self, x, y, button, modifiers):
        if button == arcade.MOUSE_BUTTON_LEFT:
            if self.chapter:
                self.chapter.click(x, y)
                if self.chapter.scene == "menu":
                    self.chapter = None
                    self.hovered = self.button_at(x, y)
                return
            action = self.button_at(x, y)
            if action:
                action()

    def new_game(self):
        self.chapter = Chapter()

    def on_update(self, delta_time):
        if self.chapter:
            self.chapter.update(delta_time)

    def on_key_press(self, key, modifiers):
        if self.chapter and self.chapter.scene == "sudoku":
            self.chapter.sudoku.key(key)
            self.chapter.check_win()

    def settings(self):
        pass

    def tutorial(self):
        pass

    def on_draw(self):
        self.clear()
        if self.chapter:
            self.chapter.draw()
            return
        arcade.draw_texture_rect(
            self.menu_background, arcade.rect.XYWH(500, 300, 1000, 600)
        )
        for y, text, action in self.buttons:
            color = CREAM
            if action == self.hovered:
                color = YELLOW
            elif action == self.new_game:
                color = ORANGE
            arcade.draw_rect_filled(
                arcade.rect.XYWH(BUTTON_X, y, BUTTON_WIDTH, BUTTON_HEIGHT), color
            )
            text.draw()


def main():
    game = MainMenu()
    arcade.run()
