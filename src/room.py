# Границы мебели и точка, где Ульяна останавливается для разговора.
FURNITURE = {
    "bed": (62, 192, 239, 496, (280, 320)),
    "chair": (782, 138, 853, 220, (740, 160)),
    "desk": (738, 192, 943, 338, (700, 260)),
    "chest": (730, 378, 938, 516, (780, 360)),
    "plant": (63, 48, 180, 172, (220, 100)),
    "door": (687, 0, 835, 58, (760, 80)),
}


def free(x, y):
    if not (60 <= x <= 940 and 40 <= y <= 460):
        return False
    for name in FURNITURE:
        left, bottom, right, top, target = FURNITURE[name]
        if left - 23 <= x <= right + 23 and bottom - 10 <= y <= top + 8:
            return False
    return True


def route(start, target):
    # Обходим соседние клетки по очереди, запоминая, откуда пришли.
    queue = [start]
    previous = {start: None}
    index = 0
    while index < len(queue):
        point = queue[index]
        index += 1
        if point == target:
            path = []
            while point != start:
                path.append(point)
                point = previous[point]
            return path
        x, y = point
        for dx, dy in [(20, 0), (-20, 0), (0, 20), (0, -20),
                       (20, 20), (-20, 20), (20, -20), (-20, -20)]:
            neighbor = (x + dx, y + dy)
            if neighbor in previous or not free(x + dx, y + dy):
                continue
            if dx and dy and not (free(x + dx, y) and free(x, y + dy)):
                continue
            previous[neighbor] = point
            queue.append(neighbor)
    return []
