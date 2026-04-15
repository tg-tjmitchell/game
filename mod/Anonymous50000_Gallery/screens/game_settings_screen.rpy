screen gallery_anonymous50000_settings_game:
    tag menu
    $ Anonymous50000_var.gallery_anonymous50000_selected_char = "game"
    $ Anonymous50000_var.gallery_anonymous50000_last_seen_screen = "gallery_anonymous50000_settings_game"

    python:
        if not ("game" in Anonymous50000_var.gallery_anonymous50000_chars):
            gallery_anonymous50000_init_char_settings()


    frame:
        background "mod/images/gallery.webp"

        has side ("t c r")
        button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main"), Function(Anonymous50000_file_facade.saveJSON)] tooltip ""

        viewport id "gallery_anonymous50000_game_settings":
            draggable True
            mousewheel True

            has vbox
            $ sorted_key = Anonymous50000_data_simplifier.giveMeSortedPlease()
            # $ Anonymous50000_output.debugPrint(sorted_key)
            $ simplified_dict = Anonymous50000_data_simplifier.getAllVarOfCurChar()
            # $ Anonymous50000_output.debugPrint(simplified_dict)

            # $ import re
            for var in sorted_key:
                if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is int:
                    bar value Anonymous50000_data_simplifier.getBarValueOfCurChar(var) range Anonymous50000_data_simplifier.getRangeBarValueOfCurChar(var) changed gallery_anonymous50000_set_value_with_bar hovered [SetVariable("Anonymous50000_var.gallery_anonymous50000_bar_selected", var)]
                    text simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var])

            $ notIn = True
            for var in sorted_key:
                if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is str:
                    # $ Anonymous50000_output.debugPrint(simplified_dict[var]["name"])
                    # $ Anonymous50000_output.debugPrint(Anonymous50000_var.gallery_anonymous50000_selected_char)
                    if (len(simplified_dict[var]["possible"]) == 0):
                        if (notIn):
                            if (re.findall(r"first_name", str(sorted_key))) and (re.findall(r"last_name", str(sorted_key))):
                                $ notIn = False
                                $ chr_name = str(simplified_dict["first_name"]["name"]) + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["first_name"])
                                $ chr_surname = str(simplified_dict["last_name"]["name"]) + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["last_name"])
                                textbutton chr_name + "  " + chr_surname action ShowMenu("cuteinput", simplified_dict[var]["name"], var, Anonymous50000_var.gallery_anonymous50000_selected_char) style "story_type_button"
                    else:
                        textbutton simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) action ShowMenu("gallery_anonymous50000_set_str_with_choice", var, simplified_dict[var]["possible"], Anonymous50000_var.gallery_anonymous50000_selected_char) style "story_type_button"

            for var in sorted_key:
                if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is bool:
                    # $ Anonymous50000_output.debugPrint(simplified_dict[var]["name"])
                    if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]:
                        textbutton simplified_dict[var]["name"] + " : {color=#00ff00}True{/color}" action [Function(gallery_anonymous50000_toggle_var_for_char, var, False)] style "story_type_button"
                    else:
                        textbutton simplified_dict[var]["name"] + " : {color=#f00}False{/color}" action [Function(gallery_anonymous50000_toggle_var_for_char, var, True)] style "story_type_button"
        vbar value YScrollValue("gallery_anonymous50000_game_settings")
