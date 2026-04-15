screen gallery_anonymous50000_settings_hero():
    tag menu
    $ Anonymous50000_var.gallery_anonymous50000_selected_char = "hero"
    $ Anonymous50000_var.gallery_anonymous50000_last_seen_screen = "gallery_anonymous50000_settings_hero"
    $ opened = True
    python:
        if not ("hero" in Anonymous50000_var.gallery_anonymous50000_chars):
            gallery_anonymous50000_init_char_settings()

    # $ Anonymous50000_output.debugPrint("Characters store address:")
    # $ Anonymous50000_output.debugPrint(Anonymous50000_var.getGirls())

    add "mod/images/gallery.webp"
    $ import re
    $ sorted_key = Anonymous50000_data_simplifier.giveMeSortedPlease()
    # $ Anonymous50000_output.debugPrint(sorted_key)
    $ simplified_dict = Anonymous50000_data_simplifier.getAllVarOfCurChar()
    # $ Anonymous50000_output.debugPrint(simplified_dict)

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        align (0.5, 0.1)

        hbox:
            textbutton simplified_dict["first_name"]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["first_name"]) action ShowMenu("cuteinput", simplified_dict["first_name"]["name"], "first_name", Anonymous50000_var.gallery_anonymous50000_selected_char) style "story_type_button"
            text "          "
            textbutton simplified_dict["last_name"]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["last_name"]) action ShowMenu("cuteinput", simplified_dict["last_name"]["name"], "first_name", Anonymous50000_var.gallery_anonymous50000_selected_char) style "story_type_button"
            text "          "
            if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["sex_hero"]:
                textbutton simplified_dict["sex_hero"]["name"] + " : male" action [Function(gallery_anonymous50000_toggle_var_for_char, "sex_hero", False)] style "story_type_button"
                text "          "
            else:
                textbutton simplified_dict["sex_hero"]["name"] + " : female" action [Function(gallery_anonymous50000_toggle_var_for_char, "sex_hero", True)] style "story_type_button"
                text "        "
            text "          "
            textbutton "Page 1" action ShowMenu("gallery_anonymous50000_settings_hero_page0") style "story_type_button"
            text "          "
            text "          "
            button action [ShowMenu("gallery_anonymous50000_main")] tooltip "" style "return_arrow_button" 

        viewport id "gallery_anonymous50000_hero_settings_bar":
            draggable True
            mousewheel True
            xmaximum 1100
            ysize config.screen_height - 98
            ypos 50
            has vbox

            for var in sorted_key:
                if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is int:
                    bar value Anonymous50000_data_simplifier.getBarValueOfCurChar(var) range Anonymous50000_data_simplifier.getRangeBarValueOfCurChar(var) changed gallery_anonymous50000_set_value_with_bar hovered [SetVariable("Anonymous50000_var.gallery_anonymous50000_bar_selected", var)]
                    text simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var])

            for var in sorted_key:
                if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is str:
                    # $ Anonymous50000_output.debugPrint(simplified_dict[var]["name"])
                    # $ Anonymous50000_output.debugPrint(Anonymous50000_var.gallery_anonymous50000_selected_char)
                    if (len(simplified_dict[var]["possible"]) != 0):
                        hbox:
                            textbutton simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) action ToggleScreenVariable("opened") style "story_type_button"
                            if opened:
                                frame:
                                    has vbox
                                    for choice in simplified_dict[var]["possible"]:
                                        textbutton choice action [Function(gallery_anonymous50000_set_string_with_choice, Anonymous50000_var.gallery_anonymous50000_selected_char, var, choice)] style "story_type_button"

        vbar value YScrollValue("gallery_anonymous50000_hero_settings_bar") ypos 50

screen gallery_anonymous50000_settings_hero_page0():
    tag menu
    $ Anonymous50000_var.gallery_anonymous50000_selected_char = "hero"
    $ Anonymous50000_var.gallery_anonymous50000_last_seen_screen = "gallery_anonymous50000_settings_hero"
    $ opened = True
    python:
        if not ("hero" in Anonymous50000_var.gallery_anonymous50000_chars):
            gallery_anonymous50000_init_char_settings()

    # $ Anonymous50000_output.debugPrint("Characters store address:")
    # $ Anonymous50000_output.debugPrint(Anonymous50000_var.getGirls())

    add "mod/images/gallery.webp"
    $ import re
    $ sorted_key = Anonymous50000_data_simplifier.giveMeSortedPlease()
    # $ Anonymous50000_output.debugPrint(sorted_key)
    $ simplified_dict = Anonymous50000_data_simplifier.getAllVarOfCurChar()
    # $ Anonymous50000_output.debugPrint(simplified_dict)

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        align (0.5, 0.1)

        hbox:
            textbutton simplified_dict["first_name"]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["first_name"]) action ShowMenu("cuteinput", simplified_dict["first_name"]["name"], "first_name", Anonymous50000_var.gallery_anonymous50000_selected_char) style "story_type_button"
            text "          "
            textbutton simplified_dict["last_name"]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["last_name"]) action ShowMenu("cuteinput", simplified_dict["last_name"]["name"], "first_name", Anonymous50000_var.gallery_anonymous50000_selected_char) style "story_type_button"
            text "          "
            if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["sex_hero"]:
                textbutton simplified_dict["sex_hero"]["name"] + " : male" action [Function(gallery_anonymous50000_toggle_var_for_char, "sex_hero", False)] style "story_type_button"
                text "          "
            else:
                textbutton simplified_dict["sex_hero"]["name"] + " : female" action [Function(gallery_anonymous50000_toggle_var_for_char, "sex_hero", True)] style "story_type_button"
                text "        "
            text "          "
            textbutton "Page 0" action ShowMenu("gallery_anonymous50000_settings_hero") style "story_type_button"
            text "          "
            text "          "
            button action [ShowMenu("gallery_anonymous50000_main")] tooltip "" style "return_arrow_button" 

        # viewport id "gallery_anonymous50000_hero_settings": # has vbox
        vpgrid id "gallery_anonymous50000_hero_settings":
            xmaximum 1000
            ysize config.screen_height - 98 # - 40 - 88
            ypos 50                
            rows 16 # cols 2
            spacing 10
            transpose True
            draggable True
            mousewheel True

            for var in sorted_key:
                        # $ Anonymous50000_output.debugPrint(simplified_dict[var]["name"])
                if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is bool:
                    if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var] and simplified_dict[var]["name"] != "Sex of hero":
                        textbutton simplified_dict[var]["name"] + " : {color=#00ff00}True{/color}" action [Function(gallery_anonymous50000_toggle_var_for_char, var, False)] style "story_type_button" xsize 322
                    else:
                        if simplified_dict[var]["name"] != "Sex of hero":
                            textbutton simplified_dict[var]["name"] + " : {color=#f00}False{/color}" action [Function(gallery_anonymous50000_toggle_var_for_char, var, True)] style "story_type_button" xsize 322

        vbar value YScrollValue("gallery_anonymous50000_hero_settings") ypos 50
