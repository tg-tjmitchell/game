screen gallery_anonymous50000_set_str_with_choice(varname, possible_value, char):
    tag menu

    frame:
        background "mod/images/gallery.webp"

        has side ("t c r")

        viewport id "gallery_anonymous50000_str_choice_settings":
            draggable True
            mousewheel True

            $ possible_value.sort()

            vbox:
                for var in possible_value:
                    textbutton str(var) action [Function(gallery_anonymous50000_set_string_with_choice, char, varname, var), ShowMenu(Anonymous50000_var.gallery_anonymous50000_last_seen_screen)] style "story_type_button"

        vbar value YScrollValue("gallery_anonymous50000_str_choice_settings")

    button style "return_arrow_button" action [ShowMenu(Anonymous50000_var.gallery_anonymous50000_last_seen_screen)] tooltip ""
