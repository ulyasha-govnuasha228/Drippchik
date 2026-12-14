import arcade


GREEN = (19, 69, 57)
CREAM = (255, 242, 211)
ORANGE = (255, 126, 62)
YELLOW = (255, 198, 83)
INK = (29, 43, 41)


def box(x, y, w, h, color):
    arcade.draw_rect_filled(arcade.rect.XYWH(x, y, w, h), color)


def label(text, x, y, size, color=INK):
    return arcade.Text(text, x, y, color, size, bold=True,
                       anchor_x="center", anchor_y="center")
