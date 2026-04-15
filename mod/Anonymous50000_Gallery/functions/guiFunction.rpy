init 1000 python:
    def gallery_anonymous50000_set_value_with_bar(value=None):
        Anonymous50000_data_simplifier.setValueOfCurChar(Anonymous50000_var.gallery_anonymous50000_bar_selected, value)

        if(Anonymous50000_var.gallery_anonymous50000_chars["mod"]["enable_reload"]):
            #renpy.hide_screen(Anonymous50000_var.gallery_anonymous50000_last_seen_screen)
            #renpy.show_screen(Anonymous50000_var.gallery_anonymous50000_last_seen_screen)
            Anonymous50000_gallery_player.prepareReplayValue()
        renpy.restart_interaction()

    def gallery_anonymous50000_toggle_sex_slave():
        if(Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["status"] == "sex slave"):
            Anonymous50000_data_simplifier.setValueOfCurChar("status", "just friend")
        else:
            Anonymous50000_data_simplifier.setValueOfCurChar("status", "sex slave")
            if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_selected_char]["sub"] < 75:
                Anonymous50000_data_simplifier.setValueOfCurChar("sub", 75)

    def gallery_anonymous50000_toggle_var_for_char(varname, value, char=None):
        if(char is None):
            char = Anonymous50000_var.gallery_anonymous50000_selected_char
        Anonymous50000_data_simplifier.setValueOfChar(char, varname, value)

    def gallery_anonymous50000_set_string_with_choice(char, varname, var_value):
        Anonymous50000_data_simplifier.setValueOfChar(char, varname, var_value)
