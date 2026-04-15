screen gallery_anonymous50000_settings():
    tag menu
    $ Anonymous50000_gallery_player.prepareReplayValue()
    $ Anonymous50000_var.gallery_anonymous50000_last_seen_screen = "gallery_anonymous50000_settings"
    $ opened = True

    frame:
        background "mod/images/gallery.webp"

        has side ("t c r")
        button style "return_arrow_button" action [Hide("gallery_anonymous50000_settings"), Function(renpy.hide_screen, "gallery_anonymous50000_settings"), ShowMenu("gallery_anonymous50000_char"), Anonymous50000_gallery_player.endReplayValue(), Function(Anonymous50000_file_facade.saveJSON)] tooltip ""

        viewport id "gallery_anonymous50000_char_settings":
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
                    bar value DictValue(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char], var, Anonymous50000_data_simplifier.getRangeBarValueOfCurChar(var), offset=int(simplified_dict[var]["range_min"]), step=1)
                    text simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var])

            hbox:
                vbox:
                    $ notIn = True
                    for var in sorted_key:
                        # $ Anonymous50000_output.debugPrint(Anonymous50000_var.gallery_anonymous50000_selected_char)
                        if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is str:
                            # $ Anonymous50000_output.debugPrint(simplified_dict[var]["name"])
                            if (len(simplified_dict[var]["possible"]) == 0):
                                textbutton simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) action Call("gallery_anonymous50000_set_string", simplified_dict[var]["name"], var, Anonymous50000_var.gallery_anonymous50000_selected_char) style "story_type_button"
                            else:
                                hbox:
                                    textbutton simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) action ToggleScreenVariable("opened") style "story_type_button"
                                    if opened:
                                        frame:
                                            has vbox
                                            for choice in simplified_dict[var]["possible"]:

                                                textbutton choice action [Function(gallery_anonymous50000_set_string_with_choice, Anonymous50000_var.gallery_anonymous50000_selected_char, var, choice)] style "story_type_button"
                    if "status" in Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]:
                        if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["status"] == "sex slave" and Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["sub"] >= 75:
                            textbutton "Sex Slave : {color=#00ff00}True{/color}" action [gallery_anonymous50000_toggle_sex_slave] style "story_type_button"
                        else:
                            textbutton "Sex Slave : {color=#f00}False{/color}" action [gallery_anonymous50000_toggle_sex_slave] style "story_type_button"

                    for var in sorted_key:
                        # $ Anonymous50000_output.debugPrint(simplified_dict[var]["name"])
                        if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is bool:
                            if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]:
                                textbutton simplified_dict[var]["name"] + " : {color=#00ff00}True{/color}" action [Function(gallery_anonymous50000_toggle_var_for_char, var, False)] style "story_type_button"
                            else:
                                textbutton simplified_dict[var]["name"] + " : {color=#f00}False{/color}" action [Function(gallery_anonymous50000_toggle_var_for_char, var, True)] style "story_type_button"

        vbar value YScrollValue("gallery_anonymous50000_char_settings")
    $ pregnant = Anonymous50000_data_simplifier.getAllVarOfCurChar()["is_pregnant"]["value"]
    $ collar = Anonymous50000_data_simplifier.getAllVarOfCurChar()["flags.collared"]["value"]
    $ args = Anonymous50000_data_simplifier.getAllVarOfCurChar()["clothes"]["value"]
    add Anonymous50000_var.gallery_anonymous50000_selected_char + " " + args xalign 1.0

screen gallery_anonymous50000_current_character_apparence(clothes=Anonymous50000_data_simplifier.getAllVarOfCurChar()["clothes"]["value"]):
    tag gallery_anonymous50000_settings

    add Anonymous50000_var.gallery_anonymous50000_selected_char + " " + clothes xalign 1.0
