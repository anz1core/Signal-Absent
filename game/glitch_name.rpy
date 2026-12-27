init python:
    import random

    class GlitchText(renpy.Displayable):
        def __init__(self, min_len=4, max_len=12, **kwargs):
            super(GlitchText, self).__init__(**kwargs)
            self.min_len = min_len
            self.max_len = max_len
            self.chars = "#$%&*@?!0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            self.colors = ["#ff0044", "#6e1d1d", "#00000000", "#9c290c", "#ff8181"]

        def render(self, width, height, st, at):
            length = random.randint(self.min_len, self.max_len)
            glitch_str = "".join(random.choice(self.chars) for _ in range(length))
            glitch_color = random.choice(self.colors)

            
            t = Text(glitch_str, style="say_label", color = glitch_color)
            child_render = renpy.render(t, width, height, st, at)
            renpy.redraw(self, 0)

            return child_render
        
    def glitch_tag(tag, argument, contents):
        if argument and "-" in argument:
            min_l, max_l = map(int, argument.split("-"))
        else:
            min_l, max_l = 4, 12
        return [(renpy.TEXT_DISPLAYABLE, GlitchText(min_l, max_l))]

    config.custom_text_tags["glitch"] = glitch_tag

    def set_revealed_name(full_name, revealed_count):
        if revealed_count >= len(full_name):
            return full_name

        visible_part = full_name[:revealed_count]
        max_tail = max(2, len(full_name) - revealed_count + 3)
        
        return visible_part + "{glitch=1-" + str(max_tail) + "}{/glitch}"

default unknown_name = "{glitch}{/glitch}"
default unknown = Character("unknown_name", dynamic=True)
