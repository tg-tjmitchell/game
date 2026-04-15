init 999 python:
    acbeefcake = BaseActivity.find("wait")
    beefcake = []
    beefcake.append(MinStat("energy", 1000))
    acbeefcake.conditions.append(HeroTarget(*beefcake))
#    config.overlay_screens.append("clvngsatcm")

screen clvngsextra:
    zorder 999

#    hbox xpos 10 ypos 680 spacing 10:
#        textbutton "ATCM" action ToggleVariable("cheatstatus") style "cheats_button" xsize 75 ysize 31 text_xalign 0.5 text_yalign 0.5 text_size 20 text_color "#ffffff" text_hover_color "#828282" text_selected_color "#0099ff" text_selected_hover_color "#0099ff"
#        textbutton "Extra" action ToggleVariable("atcm_extra") style "cheats_button" xsize 75 ysize 31 text_xalign 0.5 text_yalign 0.5 text_size 20 text_color "#ffffff" text_hover_color "#828282" text_selected_color "#0099ff" text_selected_hover_color "#0099ff"

#    if atcm_extra == True:
    frame ysize 580 xsize 353 style "overlay_ui_frame":
        xpos 20 ypos 90
   # frame ysize 460 xsize 353 big xpos 20 ypos 240
        frame style "atcm_title_frame":
            pos -20,-25
            text "EXTRA MENU" style "cheats_title_frame_text" size 20
        vbox spacing 5 ypos 25:
            textbutton "UI Cheat: [experimental_cheat]" action ToggleVariable("experimental_cheat") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            textbutton "In-Game Cheat: [CHEAT]" action ToggleVariable("CHEAT") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            # textbutton "Quick phone call: [Enable_PhoneJobMod]" action ToggleVariable("Enable_PhoneJobMod") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31 # duplicate
            textbutton "Move appointment to today" action Call("move_appointment_to_today") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            # textbutton "ALL Chr STOP ask for date: [proactively_asking_4_date]" action ToggleVariable("proactively_asking_4_date") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            if hero.gender == "male":
                textbutton "Change to Female" action Call("s3x_ch4ng3_m3") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                textbutton "Fix Bree Name Error" action Call("setmame_mod") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            else:
                textbutton "Change to Male" action Call("s3x_ch4ng3_m3") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                textbutton "Fix Mike Name Error" action [SetVariable("mike.name", "Mike"), SetVariable("store.mike_name", "Mike")] style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            if config.developer:
                textbutton "Developer" action Show("_developer") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            if config.console and not config.developer:
                textbutton "Console" action [ _console.enter ] style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            textbutton "MAIN MENU" action [Hide("escape_menu"), MainMenu(confirm=True)] style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            textbutton "LOAD" action [Hide("escape_menu"), ShowMenu("load")] style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            textbutton "SAVE" action [Hide("escape_menu"), ShowMenu("game_save")] style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            textbutton "SHOW MOD GALLERY":
                action Confirm("Are you sure you want to show the Gallery?\nThis will lose unsaved progress.", [Hide("escape_menu"), ShowMenu("gallery_anonymous50000_main")])
                style "cheats_button" # confirm(message, yes_action, no_action)
                text_xalign 0.5 # ex: call screen confirm("Question?", yes_action, Return())
                text_yalign 0.63
                ysize 31
            textbutton "OPTIONS" action [Hide("escape_menu"), ShowMenu("preferences")] style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            textbutton "{b}CLOSE{/b}" action Hide("clvngsextra") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31 # hide PopUp

screen clvngsatcm:
    zorder 999
#    key "z" action ToggleVariable("cheatstatus")
    drag:
        drag_name "say"
        drag_handle (0, 0, 1.0, 1.0)

#        if cheatstatus == False:
#            frame style "cheats_title_frame" xsize 100 ysize 47:
#                ypos 80
#                xpos 150
#                textbutton " " action ToggleVariable("cheatstatus") style "cheats_button" xsize 67 ysize 47 text_xalign 0.5 text_yalign 0.63 text_size 20 xalign 0.5 yalign 0.5
#                add "gui/action_icons/button_wait.png" xalign 0.5 yalign 0.5
#        if cheatstatus == True:
        has frame style "cheats_frame"
        xsize 400
        ysize 420
        ypos 80
        xpos 150
        frame style "atcm_title_frame" xsize 160:
            pos -20, -10
            text "ATCM Menu" style "cheats_title_frame_text" size 20 xalign 0.5
        vbox ypos 25:
            hbox spacing 5:
                vbox spacing 5:
                    hbox spacing 10:
                        xpos -20
                        ysize 31
                        #HOUR
                        frame style "atcm_title_frame" ysize 31:
                            xsize 160
                            text "HOUR" style "cheats_title_frame_text" size 20 xalign 0.5 yalign 0.5
                        textbutton "-" action If ( (game.hour > 0), true = [SetVariable("game.hour", game.hour-1 )], false = [SetVariable("game.hour", 23 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                        textbutton "+" action If ( (game.hour < 23), true = [SetVariable("game.hour", game.hour+1 )], false = [SetVariable("game.hour", 0 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                            #AMPM
                        hbox spacing 5:
                            for ap in timemod:
                                if ap == AMPM:
                                    textbutton "{b}%s{/b}" % ap action SetVariable("AMPM", ap) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 65 ysize 31 text_color "#000000"
                                else:
                                    textbutton "%s" % ap action SetVariable("AMPM", ap) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 65 ysize 31
                    hbox spacing 5 ysize 31 xalign 0.5:
                        if AMPM == "AM":
                            hbox:
                                for hour in amatcm:
                                    if hour == game.hour:
                                        textbutton "{b}%s{/b}" % hour action SetVariable("game.hour", hour) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 31 ysize 31 text_color "#000000"
                                    else:
                                        textbutton "%s" % hour action SetVariable("game.hour", hour) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 31 ysize 31
                        if AMPM == "PM":
                            hbox:
                                for hour in pmatcm:
                                    if game.hour - 12 == hour or hour == game.hour:
                                        textbutton "{b}%s{/b}" % hour action If( (hour > 11), true = [SetVariable("game.hour", 12)], false = [SetVariable("game.hour", hour+12)]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 31 ysize 31 text_color "#000000"
                                    else:
                                        textbutton "%s" % hour action If( (hour > 11), true = [SetVariable("game.hour", 12)], false = [SetVariable("game.hour", hour+12)]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 31 ysize 31

                        #Days
                    hbox spacing 10:
                        xpos -20
                        ysize 31
                        frame style "atcm_title_frame":
                            ysize 31
                            xsize 160
                            text "DAY" style "cheats_title_frame_text" size 20 xalign 0.5 yalign 0.5
                        textbutton "-" action If ( (game.week_day > 1), true = [SetVariable("game.week_day", game.week_day-1 )], false = [SetVariable("game.week_day", 7 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                        textbutton "+" action If ( (game.week_day < 7), true = [SetVariable("game.week_day", game.week_day+1 )], false = [SetVariable("game.week_day", 1 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                    frame ysize 31 xfill True:
                        has hbox spacing 10 ysize 31 xalign 0.5
                        imagebutton auto "mod/images/bt_day_1_%s.png" action SetVariable("game.week_day", 1)
                        imagebutton auto "mod/images/bt_day_2_%s.png" action SetVariable("game.week_day", 2)
                        imagebutton auto "mod/images/bt_day_3_%s.png" action SetVariable("game.week_day", 3)
                        imagebutton auto "mod/images/bt_day_4_%s.png" action SetVariable("game.week_day", 4)
                        imagebutton auto "mod/images/bt_day_5_%s.png" action SetVariable("game.week_day", 5)
                        imagebutton auto "mod/images/bt_day_6_%s.png" action SetVariable("game.week_day", 6)
                        imagebutton auto "mod/images/bt_day_7_%s.png" action SetVariable("game.week_day", 7)

                        #DATE, SEASON, DAYS PLAYED
                    hbox spacing 5:
                        xpos -20
                        ysize 31
                        frame style "atcm_title_frame":
                            ysize 31
                            xsize 160
                            text "CALENDAR" style "cheats_title_frame_text" size 20 xalign 0.5 yalign 0.63
                        text "Played:" color "#ffffff" style "cheats_title_frame_text" size 20
                        textbutton "-" action SetVariable("game.days_played", game.days_played-1) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                        frame ysize 31 yalign 0.5:
                            text "[game.days_played]" color "#ffffff" style "cheats_title_frame_text" size 20 xalign 0.5 yalign 0.5
                        textbutton "+" action SetVariable("game.days_played", game.days_played+1) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31

                    frame xfill True:
                        has vbox xalign 0.5
                        hbox spacing 5 ysize 31 xalign 0.5 yalign 0.5:
                            textbutton "<" action If ( (game.season > 0), true = [SetVariable("game.season", game.season-1 )], false = [SetVariable("game.season", 3 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                            imagebutton auto "mod/images/icon_spring_%s.png" action SetVariable("game.season", 0) yalign 0.5
                            imagebutton auto "mod/images/icon_summer_%s.png" action SetVariable("game.season", 1) yalign 0.5
                            imagebutton auto "mod/images/icon_fall_%s.png" action SetVariable("game.season", 2) yalign 0.5
                            imagebutton auto "mod/images/icon_winter_%s.png" action SetVariable("game.season", 3) yalign 0.5
                            textbutton ">" action If ( (game.season < 3), true = [SetVariable("game.season", game.season+1 )], false = [SetVariable("game.season", 0 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                        hbox spacing 5 xalign 0.5 yalign 0.5:
                            textbutton "<" action If ( (game.day > 1), true = [SetVariable("game.day", game.day-1 )], false = [SetVariable("game.day", 31 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.5 text_size 30 xsize 31 ysize 150
                            vbox:
                                hbox:
                                    for dt in datcm1:
                                        if dt == game.day:
                                            textbutton "{b}0%s{/b}" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31 text_color "#000000"
                                        else:
                                            textbutton "0%s" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31
                                hbox:
                                    for dt in datcm2:
                                        if dt == game.day:
                                            if dt < 10:
                                                textbutton "{b}0%s{/b}" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31 text_color "#000000"
                                            else:
                                                textbutton "{b}%s{/b}" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31 text_color "#000000"
                                        else:
                                            if dt < 10:
                                                textbutton "0%s" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31
                                            else:
                                                textbutton "%s" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31
                                hbox:
                                    for dt in datcm3:
                                        if dt == game.day:
                                            textbutton "{b}%s{/b}" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31 text_color "#000000"
                                        else:
                                            textbutton "%s" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31
                                hbox:
                                    for dt in datcm4:
                                        if dt == game.day:
                                            textbutton "{b}%s{/b}" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31 text_color "#000000"
                                        else:
                                            textbutton "%s" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31
                                hbox:
                                    for dt in datcm5:
                                        if dt == game.day:
                                            textbutton "{b}%s{/b}" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31 text_color "#000000"
                                        else:
                                            textbutton "%s" % dt action SetVariable("game.day", dt) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 20 xsize 41 ysize 31
                            textbutton ">" action If ( (game.day < 31), true = [SetVariable("game.day", game.day+1 )], false = [SetVariable("game.day", 1 )]) style "cheats_button" text_xalign 0.5 text_yalign 0.5 text_size 30 xsize 31 ysize 150

            textbutton "{b}CLOSE{/b}" style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31 action Hide("clvngsatcm") ypos 30
