################################################################################
## Инициализация
################################################################################

init offset = -1


################################################################################
## Стили
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")
    activate_sound "<volume 0.5>sounds/pressing-a-button-on-a-ballpoint-pen-on-the-table.mp3"
    hover_sound "<volume 0.5>sounds/button_sound.mp3"

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## Внутриигровые экраны
################################################################################


## Экран разговора #############################################################
##
## Экран разговора используется для показа диалога игроку. Он использует два
## параметра — who и what — что, соответственно, имя говорящего персонажа и
## показываемый текст. (Параметр who может быть None, если имя не задано.)
##
## Этот экран должен создать текст с id "what", чтобы Ren'Py могла показать
## текст. Здесь также можно создать наложения с id "who" и id "window", чтобы
## применить к ним настройки стиля.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):
    style_prefix "say"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"


    ## Если есть боковое изображение ("голова"), показывает её поверх текста.
    ## По стандарту не показывается на варианте для мобильных устройств — мало
    ## места.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

transform tbc_pulse:
    alpha 1.0
    linear 0.8 alpha 0.25
    linear 0.8 alpha 1.0
    repeat

screen to_be_continued(chapter_title="КОНЕЦ ДЕМО-ВЕРСИИ 1.0"):
    modal True
    zorder 200

    add Solid("#08080c")

    key "dismiss" action Return()
    button:
        xfill True
        yfill True
        action Return()

    vbox:
        align (0.5, 0.5)
        spacing 20

        text "[[ SIGNAL ABSENT ]":
            xalign 0.5
            font "fonts/JetBrainsMono-Regular.ttf"
            size 20
            color "#ff453a"

        text "TO BE CONTINUED...":
            xalign 0.5
            font "fonts/JetBrainsMono-Bold.ttf"
            size 68
            color "#ffffff"

        add Solid("#ff453a") xsize 360 ysize 2 xalign 0.5

        text "[chapter_title]":
            xalign 0.5
            font "fonts/JetBrainsMono-Regular.ttf"
            size 22
            color "#888899"

    text "Нажмите, чтобы вернуться в меню":
        xalign 0.5
        yalign 0.90
        font "fonts/JetBrainsMono-Regular.ttf"
        size 18
        color "#666677"
        at tbc_pulse

screen loading(): ## Экран загрузки

    add Solid("#000000")

    vbox:
        align(0.5, 0.5)
        spacing 15

        text "SIGNAL ABSENT":
            xalign 0.5
            size 54
            color "#ffffff"
            bold True

        text "Загрузка мини-игры...":
            xalign 0.5
            size 24
            color "#888888"
            at blink_text

transform qte_shake_a:
    xoffset 0 yoffset 0
    linear 0.03 xoffset -8 yoffset 4
    linear 0.03 xoffset 8 yoffset -4
    linear 0.03 xoffset -4 yoffset -2
    linear 0.03 xoffset 0 yoffset 0

transform qte_shake_b:
    xoffset 0 yoffset 0
    linear 0.03 xoffset 8 yoffset 4
    linear 0.03 xoffset -8 yoffset -4
    linear 0.03 xoffset 4 yoffset -2
    linear 0.03 xoffset 0 yoffset 0

transform keycap_pulse:
    zoom 1.0
    linear 0.25 zoom 1.03
    linear 0.25 zoom 1.0
    repeat

screen minigame(time_limit=time_limit, difficulty=difficulty, gain=0.065, phrases=phrases):
    modal True
    zorder 200

    default progress = 0.15
    default time_left = time_limit
    default hit_count = 0
    default current_phrase = renpy.random.choice(phrases)

    add Solid("#000000b3")

    timer 0.05 repeat True action [
        SetScreenVariable("progress", max(0.0, progress - difficulty)),
        SetScreenVariable("time_left", max(0.0, time_left - 0.05)),
        If(time_left <= 0.05, Return("lose"))
    ]

    key "K_SPACE" action [
        SetScreenVariable("progress", min(1.0, progress + gain)),
        SetScreenVariable("hit_count", hit_count + 1),
        If((hit_count + 1) % 3 == 0, SetScreenVariable("current_phrase", renpy.random.choice(phrases))),
        If(progress + gain >= 1.0, Return("win"))
    ]

    frame:
        xalign 0.5
        yalign 0.5
        xsize 680
        background Solid("#ff3b30" if hit_count % 2 == 1 else "#8a1c17")
        padding (2, 2)
        at (None if hit_count == 0 else (qte_shake_a if hit_count % 2 == 1 else qte_shake_b))

        frame:
            xfill True
            background Solid("#111116f5")
            padding (30, 40)

            vbox:
                spacing 16
                xalign 0.5
                xfill True

                text "[current_phrase]": #фразы
                    text_align 0.5
                    xalign 0.5
                    size 30
                    bold True
                    color "#ff453a"
                    outlines [(2, "#000000", 0, 0)]

                frame:  #кнопка
                    xalign 0.5
                    background Solid("#2c2c34")
                    padding (35, 8)
                    at keycap_pulse

                    text "ЖМИ «ПРОБЕЛ»":
                        xalign 0.5
                        size 20
                        bold True
                        color "#ffffff"

                frame:  #шкала прогресса
                    xalign 0.5
                    xsize 404
                    ysize 24
                    background Solid("#000000")
                    padding (2, 2)

                    bar:
                        value progress
                        range 1.0
                        xsize 400
                        ysize 20
                        left_bar Solid("#ffd60a" if progress > 0.75 else "#ff453a")
                        right_bar Solid("#24242c")

                hbox:   #таймер
                    xalign 0.5
                    xsize 400
                    text "Время: [time_left:.1f] с":
                        size 18
                        color ("#ff453a" if time_left < 2.0 else "#9999a8")

                    text "[int(progress * 100)]%":  #прогресс в %
                        xalign 1.0
                        size 18
                        bold True
                        color "#ffffff"

image inhale = "images/sprites/sasha/sasha_inhale.PNG"
image holding = "images/sprites/sasha/sasha_holding.PNG"

init python:
    from math import sin as breath_sin
    from time import monotonic as breath_clock

    renpy.music.register_channel("breath_heart", mixer="sfx", loop=True)
    renpy.music.register_channel("breath_air", mixer="sfx", loop=False)

    def breath_ease(value):
        x = max(0.0, min(1.0, value))
        return x * x * (3.0 - 2.0 * x)

    class BreathingExercise:
        levels = {
            "easy":   (2, 4, 1.0),
            "normal": (3, 3, 0.7),
            "hard":   (4, 2, 0.5),
        }
        seconds = 4.0
        breath_sounds = {
            "inhale": "sounds/sasha_inhale.wav",
            "exhale": "sounds/sasha_exhale.wav",
        }
        thoughts = (
            ("НЕ ХВАТАЕТ ВОЗДУХА", "Я НЕ ВЫБЕРУСЬ", "ОНО РЯДОМ"),
            ("Стены давят.", "Не могу...", "Соберись."),
            ("Спокойно...", "Только не сейчас.", "Ещё раз."),
            ("Я здесь.", "Я жив.", "Всё ещё жив."),
        )

        def __init__(self, difficulty):
            self.cycles, self.max_errors, self.margin = self.levels.get(difficulty, self.levels["normal"])
            self.done = self.errors = 0
            self.phase = "ready"
            self.held = None
            self.message = ""
            self.elapsed = self.clock = 0.0
            self.settled_at = self.interrupted_at = 0.0
            self.last_tick = breath_clock()

        def set_phase(self, phase):
            if self.phase == phase:
                return

            self.phase = phase
            clip = self.breath_sounds.get(phase)

            if clip:
                renpy.music.play(clip, channel="breath_air", loop=False)
            else:
                renpy.music.stop(channel="breath_air", fadeout=0.08 if phase == "error" else 0)

        def fail(self, reason):
            self.errors += 1
            self.set_phase("error")
            self.message = reason
            self.interrupted_at = self.elapsed
            self.elapsed = 0.0

        def update(self, source=None, pressed=False):
            if renpy.is_skipping():
                if renpy.seen_label("breathing"):
                    return "win"
                renpy.stop_skipping()

            now = breath_clock()
            delta = min(0.25, max(0.0, now - self.last_tick))
            self.last_tick = now
            self.clock += delta
            self.elapsed += delta

            if self.phase == "error" and self.elapsed >= 1.1:

                if self.errors >= self.max_errors:
                    return "lose"

                self.set_phase("ready")
                self.elapsed = 0.0

            if self.phase in ("inhale", "hold", "exhale"):

                if self.held and self.elapsed > 2 * self.seconds + self.margin:
                    self.fail("Слишком поздно")
                elif self.elapsed >= 3 * self.seconds:

                    if self.done + 1 == self.cycles:
                        return "win"

                    self.done += 1
                    self.set_phase("ready")
                    self.elapsed = 0.0
                    self.settled_at = self.clock
                    calm = self.done / (self.cycles - 1)
                    renpy.music.set_volume(1.0 - 0.72 * calm, 1.5, channel="breath_heart")
                    renpy.music.set_volume(1.0 - 0.80 * calm, 1.5, channel="breath_air")
                elif self.elapsed >= 2 * self.seconds:
                    self.set_phase("exhale")
                elif self.elapsed >= self.seconds:
                    self.set_phase("hold")

            if source is None:
                return

            if pressed and self.held is None:
                self.held = source

                if self.phase == "ready":
                    self.set_phase("inhale")
                    self.elapsed = 0.0
                elif self.phase in ("exhale", "hold"):
                    self.fail("Дождись конца выдоха")

            elif not pressed and source == self.held:
                self.held = None

                if self.phase in ("inhale", "hold") and self.elapsed < 2 * self.seconds - self.margin:
                    self.fail("Слишком рано")

transform breath_vision(panic, mistake):
    mesh True
    shader "breath_vision"
    u_panic panic
    u_mistake mistake

style breath_text is default:
    font "fonts/JetBrainsMono-Regular.ttf"
    color "#ead1ba"
    size 26
    outlines [(1, "#08060acc", 0, 1)]

style breath_title is breath_text:
    font "fonts/JetBrainsMono-Bold.ttf"
    color "#fff5e8"
    size 66
    kerning 5

label breathing_minigame:
    window hide
    stop music fadeout 0.6
    $ renpy.music.set_volume(1.0, channel="breath_heart")
    $ renpy.music.set_volume(1.0, channel="breath_air")
    play breath_heart "sounds/heartbeat.mp3" fadein 0.6 volume 7.0
    play silence "sounds/lamps_bzz.mp3" loop fadein 1.0 volume 0.35
    call screen breathing_exercise with Dissolve(0.8)
    stop breath_heart fadeout 0.8
    stop breath_air fadeout 0.8
    stop silence fadeout 0.8
    return _return

screen breathing_exercise():

    modal True
    zorder 200

    default breath = BreathingExercise(persistent.game_difficulty)

    timer (1.0 / 60) repeat True action Function(breath.update)
    key "K_SPACE" action Function(breath.update, "space", True)
    key "keyup_anymod_K_SPACE" action Function(breath.update, "space")
    key "mousedown_1" action Function(breath.update, "mouse", True)
    key "mouseup_1" action Function(breath.update, "mouse")

    python:
        phase = breath.phase
        t = breath.elapsed
        clock = breath.clock
        step = breath.seconds
        active = phase in ("inhale", "hold", "exhale")
        part = min(2, int(t / step)) if active else 0
        progress = (t / step - part) if active else 0.0
        pose_t = breath.interrupted_at if phase == "error" else t
        strength = 1.0 - breath_ease(t / 0.65) if phase == "error" else float(active)
        lung = strength * breath_ease(min(pose_t / step, 3.0 - pose_t / step))
        blend = strength * breath_ease(0.5 + min(pose_t - step, 2 * step - pose_t) / 0.52)
        settled = breath_ease((clock - breath.settled_at) / 1.5)
        calm = max(0.0, breath.done - 1 + settled) / (breath.cycles - 1)
        panic = 1.0 - 0.75 * calm
        mistake = breath_ease(t / 0.15) * breath_ease((1.1 - t) / 0.95) if phase == "error" else 0.0
        tremor = panic * (0.9 + 1.5 * blend) + mistake * 5.0
        dx = tremor * breath_sin(clock * 17)
        dy = tremor * breath_sin(clock * 13) + 1.8 * breath_sin(clock * 2.2)
        phase_age = t - part * step
        title_alpha = 0.25 + 0.75 * breath_ease(phase_age / 0.24)

        if active:
            title_alpha *= 0.25 + 0.75 * breath_ease((step - phase_age) / 0.18)

        button_name = "ЭКРАН" if renpy.variant("touch") else ("ЛКМ" if breath.held == "mouse" else "ПРОБЕЛ")
        title = {"ready": "ДЫШИ", "inhale": "ВДОХ", "hold": "ЗАДЕРЖКА", "exhale": "ВЫДОХ", "error": "СБОЙ"}[phase]

        if phase == "error":
            hint = breath.message
        elif phase == "ready":
            hint = "ОТПУСТИ " + button_name if breath.held else ("ЗАЖМИ ЭКРАН" if renpy.variant("touch") else "ЗАЖМИ ПРОБЕЛ ИЛИ ЛКМ")
        elif not breath.held:
            hint = "НЕ НАЖИМАЙ"
        elif phase == "exhale":
            hint = "ОТПУСТИ " + button_name
        elif phase == "hold":
            hint = "ДЕРЖИ ДО ВЫДОХА"
        else:
            hint = "ДЕРЖИ " + button_name

    fixed:
        at breath_vision(panic, mistake)
        add Solid("#000")
        add "right_corridor_4" align (0.5, 0.5) zoom 1.03 blur (panic * 14) alpha (0.68 - 0.33 * panic)
        $ pose = "inhale" if blend == 0.0 else "holding"

        if 0.0 < blend < 1.0:
            $ pose = AlphaBlend(Transform(Solid("#fff"), alpha=blend), "inhale", "holding", alpha=True)

        add pose at Transform(pos=(absolute(960 + dx), absolute(1085 + dy)), anchor=(0.5, 1.0), zoom=0.385 + 0.009 * lung, subpixel=True)

    if active:

        $ thought = breath.thoughts[round(3 * breath.done / (breath.cycles - 1))][part]
        $ intensity = breath_ease(min(progress * 5, (1.0 - progress) * 4))

        text thought style "breath_text":
            pos ((316, 386), (1590, 516), (340, 617))[part]
            anchor (0.5, 0.5)
            size (36 if breath.done == 0 else 31)
            color ("#ff786a" if breath.done == 0 else "#e2d4c7")
            at Transform(alpha=0.83 * intensity, xoffset=dx * 2, yoffset=dy, subpixel=True)

    text "ЦИКЛ  [breath.done + 1] / [breath.cycles]" style "breath_text" pos (72, 54)
    text "ОШИБКИ  [breath.errors] / [breath.max_errors]" style "breath_text":
        pos (1848, 54)
        xanchor 1.0
        color ("#ff7468" if breath.errors else "#ead1ba")

    if active:

        $ count = int(step) - int(progress * step)
        $ pulse = breath_ease(min(t % 1, 1.0 - t % 1) / 0.16)

        text "[count]" style "breath_title" size 80 xalign 0.5 ypos 638 at Transform(alpha=0.35 + 0.65 * pulse)
    elif phase == "ready":
        text "Вдох 4 с  /  Задержка 4 с  /  Выдох 4 с" style "breath_text" xalign 0.5 ypos 685 at Transform(alpha=title_alpha)

    text title style "breath_title":
        xalign 0.5
        ypos 750
        color ("#ff6659" if phase == "error" else "#fff5e8")
        at Transform(alpha=title_alpha)

    hbox:
        xalign 0.5
        ypos 861
        spacing 8
        
        for i in range(4):
            fixed:
                xysize (112, 5)
                add Solid("#66544d")
                $ fill = int(112 * max(0.0, min(1.0, 4 * progress - i)))
                if fill:
                    add Solid("#ffe1b9") xsize fill alpha (breath_ease((1.0 - progress) / 0.06))

    text hint style "breath_title":
        xalign 0.5
        ypos 908
        size 34
        kerning 1
        color ("#ff8478" if phase == "error" else "#ffe1b9")

transform menu_bg_zoom:
    subpixel True
    xalign 0.5 yalign 0.5
    zoom 1.0
    linear 12.0 zoom 1.06
    linear 12.0 zoom 1.0
    repeat


image menu_slide1 = Transform("images/backgrounds/college/first_floor/holl.png", xysize=(1920, 1080))
image menu_slide2 = Transform("images/backgrounds/college/exterior.png", xysize=(1920, 1080))
image menu_slide3 = Transform("images/backgrounds/bus_outside.png", xysize=(1920, 1080))
image menu_slide4 = Transform("images/backgrounds/college/first_floor/dark_holl.png", xysize=(1920, 1080))
image menu_slide5 = Transform("images/backgrounds/college/first_floor/academic_department_open.png", xysize=(1920, 1080))
image menu_slide6 = Transform("images/backgrounds/college/fourth_floor/corridor_left.png", xysize=(1920, 1080))
image menu_slide7 = Transform("images/backgrounds/college/fourth_floor/corridor_right.png", xysize=(1920, 1080))

image main_menu_slideshow:

    "menu_slide1" with Dissolve(1.5)
    pause 5

    "menu_slide2" with Dissolve(1.5)
    size (1920, 1080)
    pause 5

    "menu_slide3" with Dissolve(1.5)
    size (1920, 1080)
    pause 5 

    "menu_slide4" with Dissolve(1.5)
    size (1920, 1080)
    pause 5

    "menu_slide5" with Dissolve(1.5)
    size (1920, 1080)
    pause 5

    "menu_slide6" with Dissolve(1.5)
    size (1920, 1080)
    pause 5

    "menu_slide7" with Dissolve(1.5)
    size (1920, 1080)
    pause 5

    repeat

init python:
    config.always_shown_screens.append("menu_background")

screen menu_background():
    zorder -10

    if main_menu:
        add "main_menu_slideshow" at menu_bg_zoom

screen timed_choice(items, time_limit=5.0, timeout_value="choice_2"):
    modal True
    zorder 200

    default time_left = time_limit
    default chosen_value = None

    add Solid("#00000088")

    # Если ничего не выбрано и время идёт — уменьшаем таймер
    if chosen_value is None:
        timer 0.01 repeat True action [
            SetScreenVariable("time_left", max(0.0, time_left - 0.01)),
            If(time_left <= 0.01, SetScreenVariable("chosen_value", timeout_value))
        ]
    else:
        # Подсвечиваем выбранный (или автовыбранный) вариант 0.45 сек и закрываем экран
        timer 0.40 action Return(chosen_value)

    vbox:
        align (0.5, 0.5)
        spacing 16
        xsize 680

        # Полоса времени
        frame:
            xfill True
            ysize 14
            background Solid("#14141aee")
            padding (2, 2)

            bar:
                value time_left
                range time_limit
                xfill True
                ysize 10
                left_bar Solid("#ff453a" if time_left < 2.0 else "#ffffff")
                right_bar Solid("#2b2b33")

        # Варианты выбора
        for caption, value in items:
            $ is_selected = (chosen_value == value)

            textbutton caption:
                xfill True
                ysize 58
                padding (25, 0)
                background (
                    Composite(
                        (680, 58),
                        (0, 0), Solid("#3a141af5"),
                        (0, 0), Solid("#ff453a", xsize=8, ysize=58)
                    ) if is_selected else Solid("#14141af0")
                )
                hover_background Composite(
                    (680, 58),
                    (0, 0), Solid("#26161cf5"),
                    (0, 0), Solid("#ff453a", xsize=5, ysize=58)
                )
                text_font "fonts/JetBrainsMono-Regular.ttf"
                text_size 24
                text_yalign 0.5
                text_xalign 0.0
                text_idle_color ("#ff453a" if is_selected else "#cccccc")
                text_hover_color "#ffffff"
                action (SetScreenVariable("chosen_value", value) if chosen_value is None else None)


## Делает namebox доступным для стилизации через объект Character.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue:
    adjust_spacing "vertical"

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos


## Экран ввода #################################################################
##
## Этот экран используется, чтобы показывать renpy.input. Это параметр запроса,
## используемый для того, чтобы дать игроку ввести в него текст.
##
## Этот экран должен создать наложение ввода с id "input", чтобы принять
## различные вводимые параметры.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xalign gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Экран выбора ################################################################
##
## Этот экран используется, чтобы показывать внутриигровые выборы,
## представленные оператором menu. Один параметр, вложения, список объектов,
## каждый с заголовком и полями действия.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"
    add Solid("#00000060")

    vbox:
        for i in items:
            if i.action is None:
                text i.caption style "choice_prompt"
                add Solid("#ff453a") xalign 0.5 xysize (56, 4) yoffset -4
                null height 4
            else:
                textbutton i.caption action i.action


## Когда этот параметр True, заголовки меню будут проговариваться рассказчиком.
## Когда False, заголовки меню будут показаны как пустые кнопки.
define config.narrator_menu = False


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    align (0.5, 0.5)
    spacing 14
    xsize 600

style choice_prompt is default:
    font "fonts/JetBrainsMono-Bold.ttf"
    size 38
    color "#fff7ef"
    outlines [(3, "#00000080", 0, 2)]
    xalign 0.5
    text_align 0.5

style choice_button is default:
    xfill True
    yminimum 76
    padding (25, 16)
    background Frame(Composite(
        (600, 76),
        (0, 0), Solid("#ffffff30"),
        (1, 1), Solid("#101015f5", xysize=(598, 74))
    ), 2, 2)
    hover_background Frame(Composite(
        (600, 76),
        (0, 0), Solid("#ff453a"),
        (5, 1), Solid("#301719", xysize=(594, 74))
    ), 6, 2)

style choice_button_text is default:
    font "fonts/JetBrainsMono-Regular.ttf"
    size 29
    align (0.5, 0.5)
    text_align 0.5
    idle_color "#ede9e5"
    hover_color "#ffffff"


## Экран быстрого меню #########################################################
##
## Быстрое меню показывается внутри игры, чтобы обеспечить лёгкий доступ к
## внеигровым меню.

screen quick_menu():

    ## Гарантирует, что оно появляется поверх других экранов.
    zorder 100

    if quick_menu and renpy.get_screen("breathing_exercise") is None:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Назад") action Rollback()
            textbutton _("История") action ShowMenu('history')
            textbutton _("Пропуск") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Авто") action Preference("auto-forward", "toggle")
            textbutton _("Скрыть") action HideInterface()
            if _in_replay:
                textbutton _("Главное меню") action Confirm(_("Вернуться к списку глав?"), EndReplay(confirm=False))
            else:
                textbutton _("Сохранить") action ShowMenu('save')
                textbutton _("Загрузить") action ShowMenu('load')
            textbutton _("Опции") action ShowMenu('preferences')


## Данный код гарантирует, что экран быстрого меню будет показан в игре в любое
## время, если только игрок не скроет интерфейс.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.button_text_properties("quick_button")


################################################################################
## Экраны Главного и Игрового меню
################################################################################

## Экран навигации #############################################################
##
## Этот экран включает в себя главное и игровое меню, и обеспечивает навигацию к
## другим меню и к началу игры.

screen navigation():

    vbox:
        style_prefix "navigation"
        pos (168, 285)
        spacing 8

        if main_menu:
            textbutton _("Начать") action Start()
        else:
            textbutton _("История") action ShowMenu("history")
            if not _in_replay:
                textbutton _("Сохранить") action ShowMenu("save")

        if not _in_replay:
            textbutton _("Загрузить") action ShowMenu("load")
        textbutton _("Об игре") action ShowMenu("about")

        if renpy.variant("pc"):
            textbutton _("Помощь") action ShowMenu("help")


style navigation_button is back_button:
    xysize (310, 62)
    padding (22, 0)
    background None
    selected_background outlined_box("#602721d9", "#c86b60")

style navigation_button_text is back_button_text:
    align (0.0, 0.5)


## Экран главного меню #########################################################
##
## Используется, чтобы показать главное меню после запуска игры.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

transform menu_edge_glitch:
    alpha 0.65
    xoffset 0
    pause 2.8
    alpha 1.0
    xoffset -14
    pause 0.06
    alpha 0.3
    xoffset 10
    pause 0.05
    alpha 0.95
    xoffset -4
    pause 0.08
    xoffset 0
    linear 0.35 alpha 0.65
    pause 4.4
    repeat

transform title_glitch:
    crop (0, 54, 960, 5)
    ypos 268
    xpos 106
    alpha 1.0
    pause 2.8
    linear 0.04 xpos 87 alpha 0.65
    pause 0.07
    xpos 115
    alpha 0.9
    pause 0.05
    linear 0.14 xpos 106 alpha 1.0
    pause 4.64
    repeat

style warning_text is settings_label:
    text_align 0.5
    kerning 0
    line_spacing 5
    xalign 0.5

screen content_warning():
    modal True

    add Solid("#0a0a0c")

    vbox:
        align (0.5, 0.5)
        xsize 1280
        spacing 50

        text _("ДИСКЛЕЙМЕР"):
            style "game_title"
            xalign 0.5
            size 54
            color "#ff514a"

        text _("Далее следует художественный текст! История содержит элементы хоррора, тревожные образы и сцены преследования. Если подобный контент вам неприятен — пожалуйста, воздержитесь от игры."):
            style "warning_text"

        text _("Данное произведение не несет в себе цели кого-либо оскорбить или задеть. Все места и персонажи выдуманы, все совпадения случайны. Мнение высказанное персонажами НЕ является мнением создателей."):
            style "warning_text"

        text _("Просьба не отчислять нас, если что-то не понравилось в тексте :("):
            style "warning_text"

        textbutton _("Продолжить"):
            style "back_button"
            xalign 0.5
            action Return()


screen main_menu():

    ## Этот тег гарантирует, что любой другой экран с тем же тегом будет
    ## заменять этот.
    tag menu

    default title = Text(renpy.translate_string(config.name), style="game_title", substitute=False)

    on "show" action Play("music", "sounds/music/Inquiry.mp3", fadein=2.5, if_changed=True)

    add "images/menu/menu_signal_overlay.png"
    add "images/menu/menu_signal_streaks.png" at menu_edge_glitch

    if gui.show_name:
        text "[[ NO SIGNAL ]":
            style "menu_status"
            pos (98, 171)

        add Crop((0, 0, 960, 54), title) pos (98, 214)
        add title_glitch(title)
        add Crop((0, 59, 960, 61), title) pos (98, 273)

    vbox:
        style_prefix "main_actions"
        pos (94, 376)
        spacing 6

        textbutton _("Продолжить") action Continue()
        textbutton _("Начать") action Start()
        textbutton _("Загрузить") action ShowMenu("load")
        textbutton _("Главы") action ShowMenu("chapters")
        textbutton _("Настройки") action ShowMenu("preferences")
        textbutton _("Выход") action Quit(confirm=not main_menu)

    add Solid("#dfc6ad"):
        pos (56, 1022)
        xysize ((1656 if gui.show_name else 1808), 2)

    if gui.show_name:
        text "[config.version]":
            style "game_version"
            pos (1864, 1022)
            anchor (1.0, 0.5)

style menu_status is default:
    font "fonts/JetBrainsMono-Regular.ttf"
    size 26
    color "#ff514a"

style game_title is default:
    font "fonts/JetBrainsMono-Bold.ttf"
    size 76
    kerning 7
    color "#ead1ba"

style game_version is menu_status:
    size 25
    color "#b59a87"

style main_actions_button is button:
    xysize (340, 78)
    padding (52, 0, 0, 0)
    background None
    hover_foreground Composite(
        (340, 78),
        (0, 23), Text("►", font="DejaVuSans.ttf", size=33, color="#f24239"),
        (32, 77), Solid("#e53f38", xsize=220, ysize=1)
    )

style main_actions_button_text is default:
    font "fonts/JetBrainsMono-Regular.ttf"
    size 39
    kerning 1
    yalign 0.5
    idle_color "#ead1ba"
    hover_color "#ff514a"
    insensitive_color "#968675"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Экран игрового меню #########################################################
##
## Всё это показывает основную, обобщённую структуру экрана игрового меню. Он
## вызывается с экраном заголовка и показывает фон, заголовок и навигацию.
##
## Параметр scroll может быть None, или "viewport", или "vpgrid", когда этот
## экран предназначается для использования с более чем одним дочерним экраном,
## включённым в него.

screen game_menu(title, scroll=None, yinitial=0.0):

    use menu_page(title, ()):
        use navigation

        add Solid("#b7a7976b") xysize (1, 622) pos (520, 285)

        if scroll == "viewport":
            viewport:
                pos (560, 285)
                xysize (1200, 622)
                style_prefix "menu_content"
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True

                vbox:
                    transclude

        elif scroll == "vpgrid":
            vpgrid:
                pos (560, 285)
                xysize (1200, 622)
                style_prefix "menu_content"
                cols 1
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True

                transclude

        else:
            fixed:
                pos (560, 285)
                xysize (1200, 622)

                transclude


## Экран Об игре ###############################################################
##
## Этот экран показывает авторскую информацию об игре и Ren'Py.
##
## В этом экране нет ничего особенного, и он служит только примером того, каким
## можно сделать свой экран.

screen about():

    tag menu

    use settings_page(_("Об игре")):
        viewport:
            pos (168, 291)
            xysize (1536, 625)
            style_prefix "menu_content"
            scrollbars "vertical"
            mousewheel True
            draggable True
            pagekeys True

            vbox:
                xmaximum 1280
                spacing 24

                text "[config.name!t] ([config.version])" style "game_name"

                if gui.about:
                    text "[gui.about!t]" style "menu_content_text"

                text _("Сделано с помощью {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]."):
                    style "menu_content_text"

                text "[renpy.license!t]" style "menu_content_text"
                text """Музыкальные композиции, используемые в игре «Signal Absent», принадлежат их авторам и правообладателям. Игра не заявляет прав на эти композиции. Если вы являетесь правообладателем и считаете, что ваша композиция использована неправомерно, пожалуйста, свяжитесь с авторами — мы удалим или заменим её.""" style "menu_content_text"


define gui.about = ""


## Экраны загрузки и сохранения ################################################
##
## Эти экраны ответственны за возможность сохранять и загружать игру. Так
## как они почти одинаковые, оба реализованы по правилам третьего экрана —
## file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save

screen save():

    tag menu

    use file_slots(_("Сохранить"))


screen load():

    tag menu

    use file_slots(_("Загрузить"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("{} страница"), auto=_("Автосохранения"), quick=_("Быстрые сохранения"))

    $ columns = gui.file_slot_cols
    $ rows = gui.file_slot_rows
    $ card_width = 432

    use menu_page(title, (
        (_("СОХРАНЕНИЕ"), [SensitiveIf(not main_menu and not _in_replay), ShowMenu("save")]),
        (_("ЗАГРУЗКА"), ShowMenu("load")),
    ), tab_width=224):
        fixed:
            order_reverse True

            button:
                style "save_page_name_button"
                pos (1752, 188)
                xanchor 1.0
                key_events True
                action page_name_value.Toggle()

                input:
                    style "save_page_name_input"
                    value page_name_value

            if FileCurrentPage() == "auto":
                $ autosaves = sorted(renpy.list_slots(r"^auto-"), key=renpy.slot_mtime, reverse=True)

                $ used_rows = (len(autosaves) + columns - 1) // columns
                $ slot_count = columns * max(rows, used_rows)
                $ autosaves += [None] * (slot_count - len(autosaves))

                vpgrid:
                    cols columns
                    xalign 0.5
                    ypos 266
                    xysize (1344, 636)
                    spacing 16
                    style_prefix "menu_content"
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True

                    for display_number, name in enumerate(autosaves, 1):
                        use save_slot(name, card_width, display_number)

            else:
                grid columns rows:
                    xalign 0.5
                    ypos 266
                    spacing 16

                    for slot in range(1, columns * rows + 1):
                        use save_slot(slot, card_width)

            hbox:
                style_prefix "save_page_number"
                xalign 0.5
                ypos 914
                spacing 8

                textbutton _("←") action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}А") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Б") action FilePage("quick")

                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)

                textbutton _("→") action FilePageNext()


screen save_slot(slot, width, display_number=None):

    $ absolute = display_number is not None
    $ number = display_number if absolute else slot
    $ occupied = slot is not None and FileLoadable(slot, slot=absolute)
    $ preview_size = (width - 32, (width - 32) * 9 // 16)
    $ details_y = preview_size[1] + 25

    fixed:
        xysize (width, details_y + 60)

        button:
            style "entry_card"
            xfill True
            yfill True
            action (FileAction(slot, slot=absolute) if slot is not None else None)
            if slot is not None and not _in_replay:
                key "save_delete" action FileDelete(slot, slot=absolute)

            fixed:
                if occupied:
                    viewport:
                        pos (16, 12)
                        xysize preview_size

                        fixed:
                            xysize preview_size
                            add Transform(FileScreenshot(slot, slot=absolute), xysize=preview_size, fit="contain") align (0.5, 0.5)

                else:
                    text _("Пустой слот"):
                        style "empty_entry"
                        xalign 0.5
                        ypos (12 + preview_size[1] // 2)
                        yanchor 0.5

                add Solid("#b7a79756") xysize (preview_size[0], 1) pos (16, details_y - 6)

                text _("Слот [number:02d]"):
                    style "entry_label"
                    pos (16, details_y)

                if occupied:
                    text FileTime(slot, slot=absolute, format=_("{#file_time}%d.%m.%Y  ·  %H:%M")):
                        style "entry_details"
                        pos (width - 16, details_y + 2)
                        xanchor 1.0

                    text FileSaveName(slot, slot=absolute):
                        style "entry_details"
                        pos (16, details_y + 29)
                        xmaximum width - 162

        if occupied and not _in_replay:
            textbutton _("Удалить"):
                style "delete_save_button"
                pos (width - 14, details_y + 29)
                xanchor 1.0
                action FileDelete(slot, slot=absolute)


style entry_card is button:
    padding (0, 0)
    background outlined_box("#161111c9", "#b4a191a4")
    hover_background outlined_box("#321e1ae2", "#ee6c61")

style entry_label is settings_label:
    size 24
    kerning 1

style entry_details is entry_label:
    color "#b9a497"
    size 20
    kerning 0

style empty_entry is entry_label:
    color "#a89285"
    size 26

style delete_save_button is button:
    padding (10, 0)
    background None
    hover_background Solid("#681f1ed9")

style delete_save_button_text is entry_details:
    hover_color "#ffd2bf"

style save_page_name_button is back_button:
    xysize (355, 54)

style save_page_name_input is entry_label:
    align (0.5, 0.5)
    text_align 0.5
    hover_color "#ff6559"

style save_page_number_button is segment_button:
    xysize (60, 53)
    selected_foreground None

style save_page_number_button_text is segment_button_text:
    size 27


## Экран настроек ##############################################################
##
## Экран настроек позволяет игроку настраивать игру под себя.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

default persistent.game_difficulty = "normal"

screen preferences():

    tag menu

    use settings_page(_("Настройки")):
        add Solid("#b7a7976b") xysize (1, 567) pos (960, 298)

        vbox:
            pos (168, 291)
            spacing 20

            if renpy.variant("pc"):
                use segmented_setting(_("Режим экрана"), 286, (
                    (_("Оконный"), Preference("display", "window")),
                    (_("Полный"), Preference("display", "fullscreen")),
                ))

            use segmented_setting(_("Сторона отката"), 236, (
                (_("Выкл."), Preference("rollback side", "disable")),
                (_("Левая"), Preference("rollback side", "left")),
                (_("Правая"), Preference("rollback side", "right")),
            ))

            use segmented_setting(_("Сложность"), 236, (
                (_("Лёгкая"), SetField(persistent, "game_difficulty", "easy")),
                (_("Обычная"), SetField(persistent, "game_difficulty", "normal")),
                (_("Сложная"), SetField(persistent, "game_difficulty", "hard")),
            ))

            use skip_settings

        vbox:
            pos (1036, 291)
            spacing 15

            use reading_settings
            use audio_settings


screen settings_page(title):
    use menu_page(title, (
        (_("НАСТРОЙКИ"), ShowMenu("preferences")),
        (_("ПОМОЩЬ"), ShowMenu("help")),
        (_("ОБ ИГРЕ"), ShowMenu("about")),
    ), tab_width=184):
        transclude


screen menu_page(title, tabs, tab_width=176):

    if not main_menu:
        add "menu_slide1"

    add "images/menu/menu_signal_overlay.png"
    add Solid("#120e0e9c")

    text "[config.name!t]":
        style "game_name"
        pos (70, 25)

    add Solid("#b7a79788") xysize (278, 2) pos (404, 55)
    add Solid("#b7a79788") xysize (388, 2) pos (1238, 55)

    hbox:
        xalign 0.5
        style_prefix "menu_tab"

        for caption, action in tabs:
            textbutton caption xsize tab_width action action

    text "[[ NO SIGNAL ]":
        style "menu_status"
        color "#d64a42"
        pos (1870, 35)
        xanchor 1.0

    add Solid("#f34238") xysize (18, 18) pos (128, 207)

    text title:
        style "page_heading"
        pos (171, 177)

    transclude

    textbutton _("← Вернуться"):
        style "back_button"
        pos (50, 991)
        action Return()

    if not main_menu:
        hbox:
            pos (352, 991)
            spacing 16
            style_prefix "back"

            if not renpy.get_screen("preferences"):
                textbutton _("Настройки") action ShowMenu("preferences")
            elif not _in_replay:
                textbutton _("Сохранения") action ShowMenu("save")

            if _in_replay:
                textbutton _("Главное меню") xsize 354 action Confirm(_("Вернуться к списку глав?"), EndReplay(confirm=False))
            else:
                textbutton _("Главное меню"):
                    action Confirm(_("Сохранить игру и вернуться в главное меню?"), Show("saving_before_main_menu"))

            textbutton _("Выход") xsize 164 action Quit(confirm=True)

    if gui.show_name:
        text "[config.version]":
            style "game_version"
            pos (1872, 1002)
            xanchor 1.0

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()


screen settings_label(title):

    hbox:
        spacing 12

        text "[[" style "label_bracket"
        text title.upper() style "settings_label"
        text "]" style "label_bracket"


screen segmented_setting(title, width, choices):

    vbox:
        spacing 12

        use settings_label(title)

        hbox:
            xpos 6

            for caption, setting in choices:
                textbutton caption:
                    style "segment_button"
                    xsize width
                    action setting


screen skip_settings():

    vbox:
        spacing 5

        use settings_label(_("Пропуск"))

        textbutton _("Весь текст"):
            style "checkbox_button"
            action Preference("skip", "toggle")

        textbutton _("После выборов"):
            style "checkbox_button"
            action Preference("after choices", "toggle")

        textbutton _("Переходы"):
            style "checkbox_button"
            action InvertSelected(Preference("transitions", "toggle"))


screen reading_settings():

    vbox:
        spacing 15

        use settings_slider(_("Скорость текста"), Preference("text speed"))
        use settings_slider(_("Авточтение"), Preference("auto-forward time"))


screen audio_settings():

    vbox:
        spacing 15

        if config.has_music:
            use settings_slider(_("Музыка"), Preference("music volume"))

        if config.has_sound:
            use settings_slider(_("Звуки"), Preference("sound volume"), config.sample_sound, "sound")

        if config.has_voice:
            use settings_slider(_("Голос"), Preference("voice volume"), config.sample_voice, "voice")

        if config.has_music or config.has_sound or config.has_voice:
            textbutton _("Без звука"):
                style "checkbox_button"
                action Preference("all mute", "toggle")


screen settings_slider(title, setting, sample=None, channel=None):

    vbox:
        spacing 9

        use settings_label(title)

        hbox:
            spacing 12
            xpos 30

            add slider_bracket
            add SettingsSlider(value=setting, style="settings_bar", alt=title)
            add slider_bracket at mirror_bracket

            if sample:
                textbutton _("Тест"):
                    style "back_button"
                    xsize 118
                    ysize 44
                    action Play(channel, sample)


transform mirror_bracket:
    xzoom -1.0


init python:
    def menu_content_link_style(target):
        return style.menu_content_link

    def outlined_box(fill, edge):
        return Frame(Composite(
            (6, 6),
            (0, 0), Solid(edge, xysize=(6, 2)),
            (0, 4), Solid(edge, xysize=(6, 2)),
            (0, 2), Solid(edge, xysize=(2, 2)),
            (4, 2), Solid(edge, xysize=(2, 2)),
            (2, 2), Solid(fill, xysize=(2, 2))
        ), 2, 2)

    class SettingsSlider(renpy.display.behavior.Bar):
        lit = Solid("#be3b31", xysize=(16, 16))
        unlit = Solid("#514742", xysize=(16, 16))
        hover_lit = Solid("#ed5145", xysize=(16, 16))
        hover_unlit = Solid("#675a52", xysize=(16, 16))

        def render(self, width, height, st, at):
            track = super().render(width, height, st, at)
            adjustment = self.adjustment
            count = 32
            filled = int(count * adjustment.value / adjustment.range + 0.5) if adjustment.range else 0
            focused = self.is_focused()
            lit = renpy.render(self.hover_lit if focused else self.lit, 16, 16, st, at)
            unlit = renpy.render(self.hover_unlit if focused else self.unlit, 16, 16, st, at)
            for index in range(count):
                track.blit(lit if index < filled else unlit, (index * 20 + 2, 14))
            return track


define slider_bracket = Composite(
    (9, 44),
    (0, 3), Solid("#c8b7a4", xysize=(2, 38)),
    (0, 3), Solid("#c8b7a4", xysize=(9, 2)),
    (0, 39), Solid("#c8b7a4", xysize=(9, 2))
)

define checkbox_outline = outlined_box("#1610108c", "#c8b7a4")

style game_name is default:
    font "fonts/JetBrainsMono-Bold.ttf"
    size 37
    color "#ead1ba"

style menu_content_text is settings_label:
    size 28
    kerning 0
    line_spacing 5
    hyperlink_functions (menu_content_link_style, hyperlink_function, None, hyperlink_sensitive)

style menu_content_link is hyperlink_text:
    color "#ff6559"
    hover_color "#ffd1bd"

style menu_content_vscrollbar is gui_vscrollbar:
    xsize 8
    base_bar Solid("#514742")
    thumb Solid("#be3b31")
    hover_thumb Solid("#ed5145")
    unscrollable "hide"

style page_heading is game_name:
    size 57

style settings_label is default:
    font "fonts/JetBrainsMono-Regular.ttf"
    color "#ead1ba"
    size 27
    kerning 2

style label_bracket is settings_label:
    color "#e34a40"

style menu_tab_button is button:
    xysize (176, 90)
    padding (0, 0)
    background None
    hover_background Solid("#ef4b421a")
    selected_foreground Transform(Composite(
        (106, 13),
        (0, 6), Solid("#b94037", xysize=(106, 2)),
        (47, 0), Solid("#fd463b", xysize=(12, 12))
    ), xalign=0.5, yalign=1.0)

style menu_tab_button_text is settings_label:
    align (0.5, 0.46)
    size 34
    kerning 0
    idle_color "#a8998b"
    selected_color "#f3dec9"
    hover_color "#f3dec9"

style segment_button is button:
    ysize 58
    padding (0, 0)
    background outlined_box("#161111bb", "#b4a191c9")
    hover_background outlined_box("#342221db", "#c8b7a4")
    selected_background outlined_box("#742821df", "#e7b0a5")
    selected_hover_background outlined_box("#87312aee", "#ebbaaf")

style segment_button_text is settings_label:
    align (0.5, 0.5)
    size 31
    kerning 1
    hover_color "#fff1df"

style checkbox_button is button:
    xsize 480
    ysize 40
    padding (86, 0, 0, 0)
    background None
    foreground Transform(checkbox_outline, xysize=(35, 30), xpos=21, yalign=0.5)
    selected_foreground Composite(
        (480, 40),
        (21, 5), Transform(checkbox_outline, xysize=(35, 30)),
        (29, 12), Solid("#ed473d", xysize=(19, 16))
    )

style checkbox_button_text is settings_label:
    yalign 0.5
    size 30
    kerning 1
    hover_color "#ff6559"

style settings_bar is slider:
    xysize (640, 44)
    bar_resizing True
    left_bar None
    right_bar None
    thumb None
    thumb_shadow None
    left_gutter 0
    right_gutter 0

style back_button is button:
    xysize (286, 58)
    padding (0, 0)
    background outlined_box("#161111c9", "#c8b7a4")
    hover_background outlined_box("#672620df", "#e7b0a5")

style back_button_text is settings_label:
    align (0.5, 0.5)
    size 30
    kerning 1
    hover_color "#fff1df"



## Экран истории ###############################################################
##
## Этот экран показывает игроку историю диалогов.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu
    predict False

    use game_menu(_("История"), scroll="viewport", yinitial=1.0):
        vbox:
            xsize 1152
            spacing 18

            for h in _history_list:
                frame:
                    style "dialogue_entry"

                    vbox:
                        spacing 8

                        if h.who:
                            text h.who:
                                style "speaker_name"
                                color h.who_args.get("color", "#ff6559")

                        $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                        text what style "menu_content_text"

            if not _history_list:
                text _("История диалогов пуста.") style "empty_entry"


define gui.history_allow_tags = set()


style dialogue_entry is empty:
    xfill True
    padding (24, 18)
    background outlined_box("#171110bb", "#b4a19159")

style speaker_name is menu_content_text:
    font "fonts/JetBrainsMono-Bold.ttf"
    size 25


## Экран помощи ################################################################

screen help():

    tag menu

    use settings_page(_("Помощь")):
        text _("Не ищи помощи :)"):
            style "menu_content_text"
            color "#ff514a"
            size 40
            pos (168, 291)


################################################################################
## Дополнительные экраны
################################################################################


## Экран подтверждения #########################################################
##
## Экран подтверждения вызывается, когда Ren'Py хочет спросить у игрока вопрос
## Да или Нет.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):
    
    ## Гарантирует, что другие экраны будут недоступны, пока показан этот экран.
    modal True
    zorder 200

    style_prefix "confirm"

    $ prompt = renpy.translate_string(message)
    $ detail = None

    if "\n" in prompt and message == layout.MAIN_MENU:
        $ prompt, detail = prompt.split("\n", 1)
    elif "\n" in prompt and message == layout.LOADING:
        $ detail, prompt = prompt.split("\n", 1)

    add Solid("#0b090bb8")

    frame:

        vbox:
            xfill True
            spacing 28

            hbox:
                xalign 0.5
                use settings_label(_("Подтверждение"))

            add Solid("#b7a79768") xysize (900, 1)

            vbox:
                xfill True
                spacing 12

                text prompt style "confirm_prompt_text"

                if detail:
                    text detail style "confirm_detail_text"

            hbox:
                xalign 0.5
                spacing 16

                textbutton _("Да") action yes_action
                textbutton _("Нет") action no_action default_focus True
    
    ## Правый клик и esc, как ответ "Нет".
    key "game_menu" action no_action


style confirm_frame is empty:
    background outlined_box("#181110f7", "#b59f8b")
    xsize 980
    padding (40, 34)
    align (0.5, 0.5)

style confirm_prompt_text is settings_label:
    xalign 0.5
    text_align 0.5
    xmaximum 900
    size 27
    kerning 0
    line_spacing 4
    layout "tex"

style confirm_detail_text is confirm_prompt_text:
    color "#b59a87"
    size 23

style confirm_button is back_button:
    xysize (190, 60)

style confirm_button_text is back_button_text


## Экран индикатора пропуска ###################################################
##
## Экран индикатора пропуска появляется для того, чтобы показать, что идёт
## пропуск.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Пропускаю")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## Эта трансформация используется, чтобы мигать стрелками одна за другой.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## Нам надо использовать шрифт, имеющий в себе символ U+25B8 (стрелку выше).
    font "DejaVuSans.ttf"


## Экран уведомлений ###########################################################
##
## Экран уведомлений используется, чтобы показать игроку оповещение. (Например,
## когда игра автосохранилась, или был сделан скриншот)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


init python:
    def show_autosave_indicator():
        if main_menu or _in_replay:
            return

        renpy.hide_screen("autosave_indicator")
        renpy.show_screen("autosave_indicator")
        renpy.restart_interaction()

    def notify_autosave_written(slotname):
        if slotname == "_auto" or slotname.startswith("auto-"):
            renpy.invoke_in_main_thread(show_autosave_indicator)

    config.save_callbacks.append(notify_autosave_written)


screen saving_before_main_menu():
    modal True
    zorder 200

    add Solid("#0009")
    text _("Автосохранение…") style "entry_label" align (0.5, 0.5)

    key "game_menu" action NullAction()
    timer 0.1 repeat True action Function(run_autosaves.save_and_return_to_main_menu)


screen autosave_indicator():
    zorder 110

    frame at notify_appear:
        xalign 1.0
        xoffset -48
        ypos 64
        background outlined_box("#161111e6", "#b4a191a4")
        padding (18, 12)

        hbox:
            spacing 14

            add Solid("#ff453a") xysize (10, 10) yalign 0.5
            text _("Автосохранение") style "entry_label" yalign 0.5

    timer 2.0 action Hide("autosave_indicator")


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## Экран NVL ###################################################################
##
## Этот экран используется в диалогах и меню режима NVL.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Показывает диалог или в vpgrid, или в vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Показывает меню, если есть. Меню может показываться некорректно, если
        ## config.narrator_menu установлено на True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## Это контролирует максимальное число строк NVL, могущих показываться за раз.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background Solid("#000000b3")
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    text_align gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    text_align gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    text_align gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.button_text_properties("nvl_button")



################################################################################
## Мобильные варианты
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Раз мышь может не использоваться, мы заменили быстрое меню версией,
## использующей меньше кнопок, но больших по размеру, чтобы их было легче
## касаться.
screen quick_menu():
    variant "touch"

    zorder 100

    if renpy.get_screen("breathing_exercise") is None:
        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Назад") action Rollback()
            textbutton _("Пропуск") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Авто") action Preference("auto-forward", "toggle")
            textbutton _("Меню") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style main_menu_nav_button_text:
    font "fonts/JetBrainsMono-Regular.ttf"
    size 28
    idle_color "#cccccc"
    hover_color "#861010"
    xalign 0.0

style main_menu_nav_button:
    xsize 300
    padding (24, 12)
    background Solid("#00000033")
    hover_background Composite(
        (300, 60),
        (0, 0), Solid("#22161af2"),
        (0, 0), Solid("#ff453a", xsize=5, ysize=60)
    )

