define filter_input = VariableInputValue(variable = "filter_answer", returnable = True)
default filter_answer = ""

define name_input = VariableInputValue(variable = "name_answer", returnable = True)
default name_answer = "Major"

screen filterme(rarefy):
    tag menu
    modal True
    add "mod/images/gallery.webp"
    zorder 200
    style_prefix "confirm"

    frame:
        style "invisible_frame"
        # xysize 545, 130
        align (0.5, 0.5)
        has vbox
        textbutton "    Input to filter(empty all):    ":
            xalign 0.5 # 0.05
            text_size 30
            text_color "#00688c"
            background Frame("gui/pname_box.png", Borders(15, 15, 15, 15), tile=gui.frame_tile)
        frame:
            align (0.05, 0.5)
            xysize 988,69 # 1188,80 # 450,60
            background Frame("gui/prompt/prompt_box.png", Borders(40, 40, 40, 40))
            input default "":
                yalign 0.5 #
                value filter_input
                # allow "0123456789abcdefABCDEF" #
                exclude "*{}[]()"
                size 48 # 30 # 20
                color "#FFF" # "#00688c" Blue Lagoon
                # length 34
                # ypos -20
                copypaste True

        if rarefy == "1":
            textbutton " Please wait ":
                style "custom_button"
                action [Jump("gallery_anonymous50000_search_keyword"), Hide('filterme')]
                align (0.95, 0.97)
                keysym ('K_RETURN', 'K_KP_ENTER')
        if rarefy == "2":
            textbutton " Please wait ":
                style "custom_button"
                action [Jump("gallery_anonymous50000_search_all_except_gallery_keyword"), Hide('filterme')]
                align (0.95, 0.97)
                keysym ('K_RETURN', 'K_KP_ENTER')
        if rarefy == "3":
            textbutton " Please wait ":
                style "custom_button" action [Jump("gallery_anonymous50000_search_all_keyword"), Hide('filterme')]
                align (0.95, 0.97)
                keysym ('K_RETURN', 'K_KP_ENTER')
    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main")] tooltip ""

screen cuteinput(display_name, var, char):
    modal True
    zorder 200
    style_prefix "confirm"
    frame:
        style "invisible_frame"
        xysize 545, 130
        align (0.5, 0.5)
        frame:
            align (0.5, 0.5)
            xysize 450,60
            background Frame("gui/prompt/prompt_box.png", Borders(40, 40, 40, 40))
            input default display_name:
                value name_input
                exclude "*{}[]()"
                size 20
                color "#FFF"
                length 34
                ypos -20
        textbutton "Input variable value:":
            xalign 0.05
            text_size 20
            text_color "#00688c"
            background Frame("gui/pname_box.png", Borders(15, 15, 15, 15), tile=gui.frame_tile)
        textbutton "Done":
            style "custom_button"
            action [Call("gallery_anonymous50000_set_string", name_answer, var, char), Hide('cuteinput')]
            xalign 0.95
            yalign 0.85
            keysym ('K_RETURN', 'K_KP_ENTER')
