screen gallery_anonymous50000_searched_scene(keyword):
    tag menu

    # $ Anonymous50000_output.infoPrint("Starting to search string into the gallery")
    add "mod/images/gallery.webp"

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        xalign 0.1

        vpgrid id "gallery_anonymous50000_search_view":
            xmaximum 1100
            ysize config.screen_height - 40
            cols 4
            spacing 10
            transpose True
            draggable True
            mousewheel True

            $ import re
            for char in Anonymous50000_var.gallery_anonymous50000_label.keys():
                for gal_item in Anonymous50000_var.gallery_anonymous50000_label[char]:
                    if (re.match(".*" + keyword.lower() + ".*", gal_item.name.lower())):
                        $ notIn = True
                        if (re.findall(r"renpy|_call_|memoryview|anonymous50000|call_sleep|call_sexperience|call_select_date_time|call_cum_reaction|call_check_condom_usage|call__enter_game_menu|call__load_reload_game|call_activity_do|after_load|after_warp", gal_item.name.lower())):
                            $ notIn = False
                        if (notIn):
                            # $ Anonymous50000_output.debugPrint(label_.lower())

                            button:
                                style "gallery_button" xysize (250, 69)
                                vbox:
                                    xysize (250, 69)
                                    text gal_item.name size 18 adjust_spacing True # align(0.0, 0.2)
                                action Replay(gal_item.label, locked=False)
            # $ Anonymous50000_output.infoPrint("Scene crawling Ended with success")

        vbar:
            value YScrollValue("gallery_anonymous50000_search_view")
            left_bar "gui/inv/vertical_idle_bar.png"
            right_bar "gui/inv/vertical_idle_bar.png"
            thumb "gui/inv/vertical_idle_thumb.png"
            thumb_offset 63
            left_gutter 63
            right_gutter 63
            maximum 11,359
            xpos 1100
            yalign 0.5
    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main")] tooltip ""
