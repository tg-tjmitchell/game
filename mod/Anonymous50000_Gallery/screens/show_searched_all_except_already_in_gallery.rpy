screen gallery_anonymous50000_searched_all_except_already_in_gallery(keyword):
    tag menu

    # $ Anonymous50000_output.infoPrint("Starting to search all the scene except already in gallery")
    add "mod/images/gallery.webp"

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        xalign 0.1
        vpgrid id "gallery_anonymous50000_searched_all_except_already_in_gallery":
            xmaximum 1100
            ysize config.screen_height - 40
            cols 3
            spacing 10
            transpose True
            draggable True
            mousewheel True

            $ sorted_label = []
            $ import re
            for label_ in renpy.get_all_labels():
                $ sorted_label.append(str(label_))
            $ sorted_label.sort()
            for label_ in sorted_label:
                if (re.match(".*" + keyword.lower() + ".*", label_.lower())):
                    $ notIn = True
                    for char in Anonymous50000_var.gallery_anonymous50000_label.keys():
                        for gal_item in Anonymous50000_var.gallery_anonymous50000_label[char]:
                            if notIn and (gal_item.getLabel().lower().replace("gallery_anonymous50000_", "") == label_.lower() or gal_item.getLabel().lower() == label_.lower()):
                                $ notIn = False
                    if (re.findall(r"renpy|_call_|memoryview|anonymous50000|call_sleep|call_sexperience|call_select_date_time|call_cum_reaction|call_check_condom_usage|call__enter_game_menu|call__load_reload_game|call_activity_do|after_load|after_warp", label_.lower())):
                        $ notIn = False
                    if (notIn):
                        # $ Anonymous50000_output.debugPrint(label_.lower())
                        hbox:
                            button:
                                style "gallery_button" xysize (250, 69)
                                vbox:
                                    xysize (250, 69)
                                    text label_.lower() size 18 adjust_spacing True # align(0.0, 0.2)
                                action [SetVariable("Anonymous50000_var.gallery_anonymous50000_replay_label_name", label_.lower()), Replay("replay_this_label_with_settings", locked=False)]
                            textbutton "Add" action [Function(gallery_anonymous50000_addFile, label_.lower())] ysize 69 style "story_type_button"

            # $ Anonymous50000_output.infoPrint("Scene crawling Ended with success")

        vbar:
            value YScrollValue("gallery_anonymous50000_searched_all_except_already_in_gallery")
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
