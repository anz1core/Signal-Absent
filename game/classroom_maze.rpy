init python in room408:
    import math
    import renpy.pygame as pygame

    renpy.music.register_channel("maze_steps", mixer="sfx", loop=False)
    FOOTSTEPS = ("sounds/sasha_step_left.wav", "sounds/sasha_step_right.wav")

    TILE = 128
    HEEL = 40
    TOE = 49
    PLAN = (
        ".....#.......#.......",
        ".###.#.#####.#.##.###",
        "...#...#...#...#.....",
        "##.#####.#.#########.",
        "...#.....#.....#.....",
        ".###.#.#######.#####.",
        ".....#...#...........",
        "######.#.#.#####.###.",
        ".......#...#.....#...",
        ".###########.#####.#.",
        ".....#.......#.....#.",
    )
    EXIT = (20, 0)
    THOUGHTS = (
        ((0, 10), "Где дверь? Я же через неё вошёл."),
        ((6, 7), "Откуда здесь столько парт?"),
        ((10, 6), "Это второй корпус?"),
        ((12, 4), "А как я сюда попал?"),
        ((9, 2), "Так… Я откуда шёл?"),
        ((0, 1), "Тише. Надо прислушаться."),
        ((4, 2), "Что за звук? Это мои шаги?"),
        ((14, 1), "Только бы не обернуться…"),
    )

    def is_cabinet(col, row):
        return PLAN[row][max(0, col-1):col+2].count("#") == 1 or col % 7 == 0

    class Classroom(renpy.Displayable):
        def __init__(self):
            super().__init__()
            atlas = "images/sprites/classroom_furniture.png"
            pieces = [
                ((50, 36, 410, 472), (124, 128)),
                ((562, 82, 410, 414), (124, 116)),
                ((1074, 82, 410, 414), (124, 116)),
                ((78, 550, 356, 466), (100, 128)),
                ((582, 550, 372, 458), (104, 128)),
                ((1094, 550, 364, 460), (112, 142)),
            ]
            self.furniture = [
                renpy.store.Transform(atlas, crop=crop, xysize=size)
                for crop, size in pieces
            ]

        def visit(self):
            return self.furniture

        def render(self, width, height, st, at):
            w, h = len(PLAN[0]) * TILE, len(PLAN) * TILE
            room = renpy.Render(w + 80, h + 160)
            canvas = room.canvas()
            rect = canvas.rect
            rect("#142338", (0, 0, w+80, h+160))
            rect("#174c86", (5, 5, w+70, h+150))
            rect("#a9adb2", (w+40, 6, 34, h+148))
            rect("#c1c5cb", (33, 111, w+14, h+16), 7)
            rect("#17283e", (74, 12, 258, 88))
            rect("#c8c9c6", (80, 18, 246, 76))

            for x in (375, 860, 1430, 1950):
                rect("#17283e", (x, 30, 34, 46))
                rect("#b7c1cc", (x+3, 32, 28, 40))

                for y in range(40, 66, 5):
                    rect("#737e8e", (x+8, y, 18, 2))

            rect("#736b69", (40, 120, w, h))
            tiles = ("#b1a39b", "#aa9a91", "#ac9e96", "#ad9d92")
            step = TILE // 2

            for row in range(len(PLAN)*2):
                for col in range(len(PLAN[0])*2):
                    tone = tiles[(col*13 + row*7 + row*col) % 4]
                    rect(tone, (40 + col*step, 120 + row*step, step-1, step-1))

            pieces = [renpy.render(p, width, height, st, at) for p in self.furniture]
            lighting = renpy.Render(w + 80, h + 160)
            shadows = lighting.canvas()
            room.blit(lighting, (0, 0))

            for row, line in enumerate(PLAN):
                for col, cell in enumerate(line):
                    if (col, row) == EXIT:
                        piece = pieces[5]
                    elif cell == ".":
                        continue
                    elif is_cabinet(col, row):
                        piece = pieces[3 + (col + row) % 2]
                    elif row in (1, 7) or col < 3 or col > 17:
                        piece = pieces[0]
                    else:
                        piece = pieces[1 if (row+col) % 4 == 0 else 2]
                    pw, ph = piece.get_size()
                    x = 40 + col*TILE + (TILE-pw)//2
                    y = 120 + (row+1)*TILE - ph

                    if (col, row) == EXIT:
                        y -= TILE - 20
                        shadows.polygon("#ffda8b", [(x+18, 123), (x+32, 123), (x+68, 206), (x+3, 206)])
                    else:
                        base = y + ph
                        shadows.polygon("#716968", [(x+8, base-40), (x+pw-8, base-40),
                            (x+pw-3, base-12), (x+pw-16, base), (x+12, base), (x+3, base-12)])
                    room.blit(piece, (x, y))
            return room

    renpy.register_shader(
        "room_408_darkness",
        glsl=100,
        variables="varying vec2 v_tex_coord;",
        fragment_300="""
            vec2 offset = (v_tex_coord - 0.5) * vec2(1920.0, 1080.0);
            float edge = smoothstep(85.0, 400.0, length(offset));
            gl_FragColor = vec4(vec3(0.018, 0.030, 0.065) * (1.0-edge), mix(0.55, 1.0, edge));
        """
    )

    class Maze(renpy.Displayable):
        keys = {
            pygame.K_w: (0, -1), pygame.K_UP: (0, -1),
            pygame.K_s: (0, 1), pygame.K_DOWN: (0, 1),
            pygame.K_a: (-1, 0), pygame.K_LEFT: (-1, 0),
            pygame.K_d: (1, 0), pygame.K_RIGHT: (1, 0),
        }
        scans = {26: (0, -1), 22: (0, 1), 4: (-1, 0), 7: (1, 0)}

        def __init__(self):
            super().__init__()
            self.room = Classroom()
            idle = renpy.store.Transform("images/sprites/sasha/chibi_sasha.PNG", xysize=(100, 100))
            stride = renpy.store.Transform("images/sprites/sasha/chibi_sasha_walk.PNG", xysize=(100, 100))
            self.walk_frames = [idle, stride]
            self.right_frames = [renpy.store.Transform(frame, xzoom=-1.0) for frame in self.walk_frames]
            self.facing_right = False
            self.shade = renpy.store.Transform(renpy.store.Solid("#000"),
                mesh=True, shader="room_408_darkness")
            self.lines = [renpy.store.Text(line, style="maze_caption") for _, line in THOUGHTS]
            self.x, self.y = 0.5, 10.5
            self.held = {}
            self.walk_phase = 0.0
            self.next_foot = 0
            self.last_step = -1.0
            self.moving = False
            self.last = None
            self.pending_thoughts = {cell: i for i, (cell, _) in enumerate(THOUGHTS)}
            self.thought = self.pending_thoughts.pop((int(self.x), int(self.y + HEEL / TILE)), None)
            self.since = 0.0

        def visit(self):
            return [self.room, self.shade] + self.walk_frames + self.right_frames + self.lines

        def per_interact(self):
            self.held.clear()
            self.moving = False
            self.last = None
            renpy.redraw(self, 0)

        def clear_at(self, x, y):
            px, py = x*TILE, y*TILE
            if not (30 <= px <= len(PLAN[0])*TILE - 30 and
                    49 <= py <= len(PLAN)*TILE - 49):
                return False
            left, right = px - 17, px + 17
            top, bottom = py + HEEL, py + TOE

            for col in range(math.floor(left/TILE), math.floor(right/TILE)+1):
                for row in range(math.floor(top/TILE), math.floor(bottom/TILE)+1):
                    if PLAN[row][col] != "#":
                        continue

                    if is_cabinet(col, row):
                        bounds = ((14, 1, 114, 126),)
                    else:
                        bounds = ((4, 12, 124, 74), (35, 74, 93, 124), (36, 1, 92, 12))

                    for x1, y1, x2, y2 in bounds:
                        if (right > col*TILE+x1 and left < col*TILE+x2 and
                                bottom > row*TILE+y1 and top < row*TILE+y2):
                            return False
            return True

        def slide_past_corner(self, dx, step):
            ahead = self.x + dx * 24 / TILE

            for sign in (1, -1):
                for pixels in range(2, 55, 2):
                    y = self.y + sign * pixels / TILE
                    if not self.clear_at(self.x, y):
                        break
                    if self.clear_at(ahead, y):
                        self.y += sign * step
                        return

        def advance(self, dt, st):
            directions = set(self.held.values())
            dx = sum(pair[0] for pair in directions)
            dy = sum(pair[1] for pair in directions)
            old_x, old_y = self.x, self.y

            if dx or dy:
                distance = 3.2 * dt / math.hypot(dx, dy)
                count = max(1, math.ceil(distance*TILE / 2))
                step = distance / count

                for _ in range(count):
                    if dx and self.clear_at(self.x + dx*step, self.y):
                        self.x += dx*step
                    elif dx and not dy:
                        self.slide_past_corner(dx, step)
                    if dy and self.clear_at(self.x, self.y + dy*step):
                        self.y += dy*step

            moved = math.hypot(self.x-old_x, self.y-old_y)

            if dt > 0:
                phase = self.walk_phase + moved / 1.6

                if moved and (not self.moving or phase >= 1.0) and st - self.last_step >= 0.34:
                    renpy.music.play(FOOTSTEPS[self.next_foot], channel="maze_steps", relative_volume=0.6)
                    self.next_foot = 1 - self.next_foot
                    self.last_step = st
                self.moving = moved > 0

                if self.x != old_x:
                    self.facing_right = self.x > old_x
                self.walk_phase = phase % 1.0 if self.moving else 0.0

            cell = (int(self.x), int(self.y + HEEL / TILE))

            if cell in self.pending_thoughts:
                self.thought = self.pending_thoughts.pop(cell)
                self.since = st
            return cell == EXIT

        def event(self, ev, x, y, st):
            if ev.type == pygame.WINDOWFOCUSLOST:
                self.held.clear()

            if ev.type in (pygame.KEYDOWN, pygame.KEYUP):
                direction = self.keys.get(ev.key) or self.scans.get(getattr(ev, "scancode", None))
                if direction:
                    if ev.type == pygame.KEYDOWN:
                        self.held[ev.key] = direction
                    else:
                        self.held.pop(ev.key, None)

                    renpy.timeout(0)
                    raise renpy.IgnoreEvent()

            dt = 0 if self.last is None else min(.05, max(0, st - self.last))
            self.last = st

            if self.advance(dt, st):
                return True

            renpy.redraw(self, 0)
            renpy.timeout(1.0 / 60)

        def render(self, width, height, st, at):
            view = renpy.Render(1920, 1080)
            room = renpy.render(self.room, 1920, 1080, st, at)
            view.blit(room, (920-round(self.x*TILE), 420-round(self.y*TILE)))

            frame = 0
            bob = 0

            if self.moving:
                frame = 1 if self.walk_phase < 0.5 else 0
                bob = -round(1.0 - math.sin(self.walk_phase * math.tau))

            frames = self.right_frames if self.facing_right else self.walk_frames
            sprite = renpy.render(frames[frame], width, height, st, at)
            view.blit(renpy.render(self.shade, width, height, st, at), (0, 0))
            shadow = renpy.Render(64, 14)
            shadow.canvas().polygon("#10101b88", [(0, 7), (15, 1), (48, 1), (63, 7), (48, 13), (15, 13)])
            view.blit(shadow, (928, 578))
            view.blit(sprite, (910, 490 + bob))

            if self.thought is not None and st - self.since < 4.5:
                line = renpy.render(self.lines[self.thought], 1700, 100, st, at)
                view.blit(line, (960 - line.get_size()[0] // 2, 915))

            return view

label classroom_maze:
    call screen classroom_escape with Dissolve(0.5)
    stop maze_steps fadeout 0.05
    stop silence fadeout 0.6
    scene right_corridor_4 with Dissolve(0.6)
    return

screen classroom_escape():
    modal True
    zorder 200
    default maze = room408.Maze()
    add Solid("#000")
    add maze
    text "Найди выход" xalign 0.5 ypos 32 style "maze_caption" color "#ead1ba" size 26
    text "WASD  /  Стрелки" xalign 0.5 ypos 1014 style "maze_caption" size 24 color "#adaca6"

style maze_caption is default:
    font "fonts/JetBrainsMono-Regular.ttf"
    size 34
    color "#ead1ba"
    outlines [(3, "#000", 0, 0)]
