screen gallery_anonymous50000_char():
    tag menu

    for loop in range(100):
        $ renpy.hide_screen("gallery_anonymous50000_current_character_apparence")

    add "mod/images/gallery.webp"

    # $ import re

    $ Anonymous50000_var.gallery_anonymous50000_label[Anonymous50000_var.gallery_anonymous50000_selected_char].sort(key=sort_gal_item_by_name)
    $ Anonymous50000_var.gallery_anonymous50000_label[Anonymous50000_var.gallery_anonymous50000_selected_char].sort(key=sort_gal_item_by_categories)

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        align (0.5, 0.1)

        hbox:
            text "        "
            if Anonymous50000_var.gallery_anonymous50000_selected_char in Anonymous50000_var.gallery_anonymous50000_chars:
                textbutton "Settings" action [ShowMenu("gallery_anonymous50000_settings")] style "story_type_button"
            text "        "

        # ToDo fix
        vpgrid id "gallery_anonymous50000_char_male":
            xmaximum 1100
            ysize config.screen_height - 40
            ypos 330
            cols 6
            # rows 2
            spacing 10
            transpose False # True

            $ categories=[]
            for gal_item in Anonymous50000_var.gallery_anonymous50000_label[Anonymous50000_var.gallery_anonymous50000_selected_char]:
                #$ Anonymous50000_output.debugPrint(gal_item)
                #$ Anonymous50000_output.debugPrint(gal_item.category + "  " + gal_item.description)
                if (gal_item.description == "female"):
                    if not (gal_item.category in categories):
                        $ categories.append(gal_item.category)
                        textbutton gal_item.category action [SetVariable("Anonymous50000_var.gallery_anonymous50000_current_category", gal_item.category), ShowMenu("gallery_anonymous50000_current_category_with_char")] style "story_type_button"

        text "Female MC!" ypos 280 size 24 outlines [(1, "#FF0000")] color "#ffffff"

        vpgrid id "gallery_anonymous50000_char":
            xmaximum 1100
            ysize config.screen_height - 40
            ypos 50
            cols 6
            # rows 6
            spacing 10
            transpose True # False

            $ categories_male=[]
            for gal_item in Anonymous50000_var.gallery_anonymous50000_label[Anonymous50000_var.gallery_anonymous50000_selected_char]:
            #    $ male = False
            #    $ matches = re.findall(r"dwayne|danny|jack|master|mike|ryan|scottie|victor|shawn|dylan", girl)
            #    if not matches:    textbutton
                if (gal_item.description == "TODO"):
                    # $ Anonymous50000_output.debugPrint(gal_item.category + "  " + gal_item.description)
                    if not (gal_item.category in categories_male):
                        $ categories_male.append(gal_item.category)
                        textbutton gal_item.category action [SetVariable("Anonymous50000_var.gallery_anonymous50000_current_category", gal_item.category), ShowMenu("gallery_anonymous50000_current_category_with_char_male")] style "story_type_button"

    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main")] tooltip ""
