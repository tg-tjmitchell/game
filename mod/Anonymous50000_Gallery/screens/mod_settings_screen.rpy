screen gallery_anonymous50000_mod_settings():
    tag menu
    $ Anonymous50000_var.gallery_anonymous50000_selected_char = "mod"
    $ Anonymous50000_var.gallery_anonymous50000_last_seen_screen = "gallery_anonymous50000_mod_settings"


    frame:
        background "mod/images/gallery.webp"

        has side ("t c r")
        button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main"), Function(Anonymous50000_file_facade.saveJSON)] tooltip ""

        viewport id "gallery_anonymous50000_mod_settings":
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

            text " "
            text " "
            text " "
            text "Warning! Reset Configuration!" size 24 outlines [(1, "#FF0000")] color "#ffffff"
            button action [Call("res3tm0d")] style "r3s3tm0d"
        vbar value YScrollValue("gallery_anonymous50000_mod_settings")

style r3s3tm0d:
    background "gui/action_icons/button_cancel.png"
    hover_background "gui/achievements/kylie_8.jpg"
    xysize (57, 44)
    align (0.95, 0.1)

label r353tm0d:
    $ persistent.anonymous50000_data = copy.deepcopy(steady_anonymous50000_data)
    $ Anonymous50000_var.data = copy.deepcopy(steady_anonymous50000_data)
    $ renpy.save_persistent()
    return

label res3tm0d:
    call screen re53tm0d
    return

screen re53tm0d():
    modal True
    zorder 200
    style_prefix "confirm"

    text "Warning! Reset Configuration!\n Are You Sure?" xalign 0.5 yalign 0.5

    textbutton "Accept":
        xpos 500
        ypos 500
        action [Call("r353tm0d"), Hide('re53tm0d')]

    textbutton "Return":
        xpos 700
        ypos 500
        action Hide('re53tm0d') # Return()  #  action renpy.quit
