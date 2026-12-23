default run_autosaves.run_id = None

init python in run_autosaves:
    from threading import current_thread, local, main_thread
    from uuid import uuid4

    background_save = local()

    def ensure_run_id():
        global run_id
        if run_id is None:
            run_id = uuid4().hex

    def autosave_prefix():
        if current_thread() is main_thread():
            ensure_run_id()
        else:
            background_save.source = (renpy.game.log, run_id)

        return "auto-run-{}-".format(run_id or uuid4().hex)

    def verify_background_autosave(metadata):
        source = getattr(background_save, "source", None)
        if source is not None:
            log, source_run_id = source
            if log is not renpy.game.log or source_run_id != run_id:
                raise renpy.loadsave.SaveAbort()

    def save_and_return_to_main_menu():
        # A background autosave can still be waiting for the main thread.
        if not renpy.loadsave.autosave_not_running.is_set():
            return

        try:
            renpy.save(autosave_prefix() + "1", extra_info=renpy.store.save_name)
        except OSError as error:
            renpy.log("Autosave before main menu failed: {}".format(error))
            renpy.hide_screen("saving_before_main_menu")
            renpy.notify(renpy.translate_string("Не удалось обновить автосохранение."))
            return

        renpy.full_restart(renpy.config.game_main_transition, save=True)

    renpy.config.autosave_slots = 1
    renpy.config.autosave_prefix_callback = autosave_prefix
    renpy.config.start_callbacks.append(ensure_run_id)
    renpy.config.after_load_callbacks.append(ensure_run_id)
    renpy.config.save_json_callbacks.append(verify_background_autosave)
