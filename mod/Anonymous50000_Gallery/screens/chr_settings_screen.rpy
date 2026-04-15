screen gallery_anonymous50000_settings_chr(girlm):
    tag menu
    # $ heroname = Anonymous50000_var.gallery_anonymous50000_chars["hero"]["first_name"]
    $ Anonymous50000_var.gallery_anonymous50000_selected_char = girlm
    $ Anonymous50000_gallery_player.prepareReplayValue()
    $ Anonymous50000_var.gallery_anonymous50000_last_seen_screen = "characters_settings_test"
    $ opened = True

    # $ import re
    frame:
        background "mod/images/gallery.webp"
        has side ("t c r")
        button style "return_arrow_button" action [Hide("characters_settings_test"), Function(renpy.hide_screen, "gallery_anonymous50000_settings_chr"), ShowMenu("gallery_anonymous50000_main"), Anonymous50000_gallery_player.endReplayValue(), Function(Anonymous50000_file_facade.saveJSON)] tooltip ""

        viewport id "gallery_anonymous50000_settings_chr":
            draggable True
            mousewheel True
            has vbox
            $ sorted_key = Anonymous50000_data_simplifier.giveMeSortedPlease()
            # $ Anonymous50000_output.debugPrint(sorted_key)
            $ simplified_dict = Anonymous50000_data_simplifier.getAllVarOfCurChar()
            # $ Anonymous50000_output.debugPrint(simplified_dict)

            for var in sorted_key:
                if type(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var]) is int:
                    bar value DictValue(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char], var, Anonymous50000_data_simplifier.getRangeBarValueOfCurChar(var), offset=int(simplified_dict[var]["range_min"]), step=1)
                    text simplified_dict[var]["name"] + " = " + str(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char][var])

            hbox:
                vbox:
                    # $ notIn = True
                    for var in sorted_key:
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
                                $ argsfod = Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["clothes"]
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["is_pregnant"]==True:
                                    $ argsfod = argsfod +" pregnant"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["is_pregnant"]==False:
                                    $ argsfod = argsfod +" -pregnant"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.collared"]==True:
                                    $ argsfod = argsfod +" collar"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.collared"]==False:
                                    $ argsfod = argsfod +" -collar"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.haircut"]==True:#"aletta", "kleio", "minami", "sasha"
                                    $ argsfod = argsfod +" haircut"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.haircut"]==False:#"aletta", "kleio", "minami", "sasha"
                                    $ argsfod = argsfod +" nohaircut"
                                textbutton simplified_dict[var]["name"] + " : {color=#00ff00}True{/color}":
                                    action [
                                            Function(gallery_anonymous50000_toggle_var_for_char, var, False)
                                            ]
                                    style "story_type_button" # xsize 322
                            else:
                                $ argsfod = Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["clothes"]
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["is_pregnant"]==True:
                                    $ argsfod = argsfod +" pregnant"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["is_pregnant"]==False:
                                    $ argsfod = argsfod +" -pregnant"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.collared"]==True:
                                    $ argsfod = argsfod +" collar"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.collared"]==False:
                                    $ argsfod = argsfod +" -collar"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.haircut"]==True:#"aletta", "kleio", "minami", "sasha"
                                    $ argsfod = argsfod +" haircut"
                                if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["flags.haircut"]==False:#"aletta", "kleio", "minami", "sasha"
                                    $ argsfod = argsfod +" nohaircut"
                                #"morgan"]"Makeup": "flags.nomakeup if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["is_pregnant"]==True:
                                #    $ argsfod = argsfod +" makeup"
                                #"morgan"]"Makeup": "flags.nomakeup if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["is_pregnant"]==False:
                                #    $ argsfod = argsfod +" -makeup"
                                textbutton simplified_dict[var]["name"] + " : {color=#f00}False{/color}" action [Function(gallery_anonymous50000_toggle_var_for_char, var, True)] style "story_type_button"

        vbar value YScrollValue("gallery_anonymous50000_settings_chr")
#    $ pregnant = Anonymous50000_data_simplifier.getAllVarOfCurChar()["is_pregnant"]["value"]
#    $ collar = Anonymous50000_data_simplifier.getAllVarOfCurChar()["flags.collared"]["value"]
#    $ args = Anonymous50000_data_simplifier.getAllVarOfCurChar()["clothes"]["value"]
#    $ pierced_piercings = [v for _, v in shown_npc.piercings.items() if v.pierced]
#    $ shown_attributes.update({pi.location for pi in pierced_piercings if pi.worn})
#    add f"[Anonymous50000_var.gallery_anonymous50000_selected_char] [args]" xalign 1.0
    add Anonymous50000_var.gallery_anonymous50000_selected_char + " " + argsfod xalign 1.0

screen characters_settings_test():
    tag menu
    add "mod/images/gallery.webp"
    $ import re

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        align (0.5, 0.1)

        text "Select Characters:" size 24 outlines [(1, "#FF0000")] color "#ffffff"
        text "          "

        vpgrid id "gallery_anonymous50000_test":
            xmaximum 1100
            ysize config.screen_height - 40
            ypos 50
            cols 6
            # rows 6
            spacing 10
            transpose True # False

            for girl in Anonymous50000_var.getGirls():
                # $ male = False
                $ matches = re.findall(r"dwayne|danny|jack|master|mike|ryan|scottie|victor|shawn|dylan|violaine", girl)
                if not matches:
                    textbutton girl action [ShowMenu("gallery_anonymous50000_settings_chr", girl)] xsize 120 style "story_type_button"

# ToDo fix        text "          "
#        text "Warning! not fully implemented! Missing code!" ypos 280 size 24 outlines [(1, "#FF0000")] color "#ffffff"
#        vpgrid id "gallery_anonymous50000_test_male":
#            xmaximum 1100
#            ysize config.screen_height - 40
#            ypos 330
#            cols 6
            # rows 2
#            spacing 10
#            transpose False # True
#            for girl in Anonymous50000_var.getGirls():
#                $ male = True
#                if (re.findall(r"dwayne|danny|jack|master|mike|ryan|scottie|victor", girl)): #|shawn|dylan|violaine
#                    textbutton girl action [ShowMenu("gallery_anonymous50000_settings_chr", girl)] xsize 100 style "story_type_button"

    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main")] tooltip ""
