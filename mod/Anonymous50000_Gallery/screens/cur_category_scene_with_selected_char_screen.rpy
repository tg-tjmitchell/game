screen gallery_anonymous50000_current_category_with_char():
    tag menu

    add "mod/images/gallery.webp"

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        xalign 0.1
        vpgrid id "gallery_anonymous50000_cur_cat_char":
            xmaximum 1100
            ysize config.screen_height - 40
            cols 4
            spacing 10
            transpose True
            draggable True
            mousewheel True

            for gal_item in Anonymous50000_var.gallery_anonymous50000_label[Anonymous50000_var.gallery_anonymous50000_selected_char]:
                if (gal_item.description == "female"):
                    if (gal_item.category == Anonymous50000_var.gallery_anonymous50000_current_category):
            #           $ Anonymous50000_output.debugPrint(gal_item.category + "  step2  " + gal_item.description)

                        button:
                            style "gallery_button" xysize (250, 69)
                            vbox:
                                xysize (250, 69)
                                text gal_item.name size 18 adjust_spacing True # align(0.0, 0.2)
                            action Replay(gal_item.label, locked=False)

        vbar:
            value YScrollValue("gallery_anonymous50000_cur_cat_char")
            left_bar "gui/inv/vertical_idle_bar.png"
            right_bar "gui/inv/vertical_idle_bar.png"
            thumb "gui/inv/vertical_idle_thumb.png"
            thumb_offset 63
            left_gutter 63
            right_gutter 63
            maximum 11,359
            xpos 1100
            yalign 0.5
    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_char")] tooltip ""

screen gallery_anonymous50000_current_category_with_char_male():
    tag menu

    add "mod/images/gallery.webp"

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        xalign 0.1
        vpgrid id "gallery_anonymous50000_cur_cat_char_male":
            xmaximum 1100
            ysize config.screen_height - 40
            cols 4
            spacing 10
            transpose True
            draggable True
            mousewheel True

            for gal_item in Anonymous50000_var.gallery_anonymous50000_label[Anonymous50000_var.gallery_anonymous50000_selected_char]:
                if (gal_item.description == "TODO"):
                    if (gal_item.category == Anonymous50000_var.gallery_anonymous50000_current_category):
            #           $ Anonymous50000_output.debugPrint(gal_item.category + "  step2  " + gal_item.description)

                        button:
                            style "gallery_button" xysize (250, 69)
                            vbox:
                                xysize (250, 69)
                                text gal_item.name size 18 adjust_spacing True # align(0.0, 0.2)
                            action Replay(gal_item.label, locked=False)

        vbar:
            value YScrollValue("gallery_anonymous50000_cur_cat_char_male")
            left_bar "gui/inv/vertical_idle_bar.png"
            right_bar "gui/inv/vertical_idle_bar.png"
            thumb "gui/inv/vertical_idle_thumb.png"
            thumb_offset 63
            left_gutter 63
            right_gutter 63
            maximum 11,359
            xpos 1100
            yalign 0.5
    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_char")] tooltip ""
