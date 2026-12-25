define chapter_titles = {
    1: "Сгорающая память",
    2: "Железное легкое"
}
define chapter_numbers = (1, 2, 3, 4, 5)
define chapters_in_development = {3, 4, 5} # Номера не законченных глав
define config.no_replay_seen = True
default persistent.chapter_checkpoints = {}
default persistent.chapter_runs = {}
default persistent.active_chapter_run = None

init python:
    def active_chapter_checkpoints():
        return persistent.chapter_runs.get(
            persistent.active_chapter_run, persistent.chapter_checkpoints
        )

    def activate_chapter_run(new_game=False):
        run_autosaves.ensure_run_id()
        run_id = run_autosaves.run_id
        if new_game:
            persistent.chapter_runs[run_id] = {}
        elif run_id not in persistent.chapter_runs:
            persistent.chapter_runs[run_id] = dict(persistent.chapter_checkpoints)

        persistent.active_chapter_run = run_id
        renpy.save_persistent()

    def prepare_chapter(number):
        if persistent.active_chapter_run is not None:
            run_autosaves.run_id = persistent.active_chapter_run
        else:
            activate_chapter_run()

        checkpoint = active_chapter_checkpoints().get(number, {})
        store.sanity = checkpoint.get("sanity", 0)

    config.after_load_callbacks.append(activate_chapter_run)

label chapter_intro(number):
    stop music fadeout 1.5
    if not _in_replay and number not in active_chapter_checkpoints():
        $ active_chapter_checkpoints()[number] = {"sanity": sanity}
        $ renpy.save_persistent()

    call screen chapter_title_card(number)
    return


transform chapter_title_fade:
    alpha 0.0
    ease 0.22 alpha 1.0
    pause 1.82
    ease 0.36 alpha 0.0


transform chapter_title_glitch(shift, resting_alpha, glitch_alpha):
    xoffset 0 alpha resting_alpha

    time 0.37
    xoffset shift alpha glitch_alpha
    pause 0.04
    xoffset (-shift)
    pause 0.04
    xoffset (shift * 0.60)
    pause 0.07
    xoffset 0 alpha resting_alpha

    time 1.67
    xoffset (-shift * 0.70) alpha glitch_alpha
    pause 0.04
    xoffset (shift * 0.85)
    pause 0.05
    xoffset (-shift * 0.40)
    pause 0.08
    xoffset 0 alpha resting_alpha


transform chapter_title_crop(top, height):
    crop (0, top, 1680, height)
    ypos top


screen chapter_title_contents(number, title, tint=None):
    vbox:
        align (0.5, 0.5)
        spacing 20

        text _("Глава [number]"):
            style "menu_status"
            xalign 0.5
            size (28 if title else 64)
            color (tint or "#d45b54")

        if title:
            text title:
                style "game_title"
                xalign 0.5
                text_align 0.5
                xmaximum 1500
                size 64
                color (tint or "#ead1ba")

        add Solid(tint or "#d45b54") xysize (180, 2) xalign 0.5


screen chapter_title_slice(number, title, top, height, shift, tint):
    fixed at chapter_title_crop(top, height), chapter_title_glitch(shift, 0.0, 0.72):
        xysize (1680, 300)
        use chapter_title_contents(number, title, tint)


screen chapter_title_card(number):
    modal True
    zorder 110

    $ title = chapter_titles.get(number)
    timer 2.4 action Return()

    fixed at chapter_title_fade:
        add Solid("#0a0a0c")

        fixed:
            align (0.5, 0.5)
            xysize (1680, 300)

            fixed at chapter_title_glitch(3, 1.0, 0.86):
                xysize (1680, 300)
                use chapter_title_contents(number, title)

            use chapter_title_slice(number, title, 96, 5, 9, "#d64e49")
            use chapter_title_slice(number, title, 142, 8, 24, "#d85652")
            use chapter_title_slice(number, title, 154, 7, -21, "#599da3")
            use chapter_title_slice(number, title, 173, 7, 17, "#d85652")
            use chapter_title_slice(number, title, 188, 5, -12, "#799ea3")

            fixed at chapter_title_glitch(26, 0.0, 0.65):
                add Solid("#983b3b") pos (220, 111) xysize (66, 2)
                add Solid("#804648") pos (1310, 130) xysize (92, 1)
                add Solid("#4d676c") pos (1094, 201) xysize (52, 2)
                add Solid("#743037") pos (390, 235) xysize (77, 1)


screen chapters():
    tag menu

    use menu_page(_("Главы"), ()):
        vbox:
            pos (171, 275)
            spacing 16

            for number in chapter_numbers:
                $ entry = "chapter_{}".format(number)
                $ checkpoint = active_chapter_checkpoints().get(number)
                $ legacy_start = number == 1 and renpy.seen_label("start")
                $ in_development = number in chapters_in_development
                $ unlocked = not in_development and renpy.has_label(entry) and (checkpoint is not None or legacy_start)
                $ title = chapter_titles.get(number)

                button:
                    style "entry_card"
                    xysize (960, 102)
                    sensitive unlocked
                    action [Function(prepare_chapter, number), Start(entry)]

                    hbox:
                        xpos 28
                        yalign 0.5
                        spacing 28

                        text _("Глава [number]"):
                            style "entry_label"
                            color ("#ead1ba" if unlocked else "#a89285")

                        if in_development:
                            text _("В разработке"):
                                style "entry_details"
                                color "#ce9275"
                        elif unlocked and title:
                            text title style "entry_label"
                        elif not unlocked:
                            text _("Закрыта") style "entry_details"
