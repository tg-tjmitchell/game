init -2 python:
    Activity(**{
        "name": "rewindforward",
        "duration": 0,
        "conditions": [
            HeroTarget(
                Not(IsActivity("interact")),
                ),
            ],
        "display_name": "REWIND | FORWARD",
        "icon":"wait",
        "label": "cheatst1m3"
        })

label cheatst1m3:
    call screen callcheatst1m3
    return

label rewindtime:
    if game.hour - wait_duration < 0:
        scene bg black with dissolve
        $ game.pass_time(0)
        pause 0.1
        return
    else:
        scene bg black with dissolve
        $ game.pass_time(-wait_duration)
        pause 0.1
        return

label forwardtime:
    scene bg black with dissolve
    $ game.pass_time(wait_duration)
    pause 0.1
    return

label cheatstime:
    call screen advancedtimemenu
    return

screen callcheatst1m3: # advancedtimemenu:
    modal True
    layer "ui"
    frame:
        style "invisible_frame"
        # xysize 545, 130
        xalign 0.3 ypos 50
        hbox:
            imagebutton:
                #Button
                insensitive "mod/images/time/btn_time_manage.webp"
                # sensitive unlock_end == True
                idle "mod/images/time/btn_time_manage.webp"
                hover "mod/images/time/btn_time_manage.webp"
            text "        "
            imagebutton: # Button "Rewind Time"
                insensitive "mod/images/time/btn_rewind.webp"
                idle "mod/images/time/btn_rewind.webp"
                hover "mod/images/time/btn_rewind.webp"
                action [Jump("rewind_time")]
            text "        "
            imagebutton: # Button "Advanced Wait"
                insensitive "mod/images/time/btn_wait.webp"
                idle "mod/images/time/btn_wait.webp"
                hover "mod/images/time/btn_wait.webp"
                action [Jump("advanced_wait")]
    frame style "cheats_frame":
        ypos 100
        xpos 0

        has vbox
        spacing 4
        frame style "atcm_title_frame":
            text "REWIND TO :  " style "cheats_title_frame_text" color "#000000" size 20
        frame style "cheats_frame" xfill True:
            if game.hour == 0:
                textbutton "You can't rewind before 00:00":
                    text_style "atcm_button_text2"
                    style "cheats_button"
            else:
                vbox:
                    python:
                        dayp = game.calendar.day_of_week_name.capitalize()
                    textbutton dayp alt "" text_style "atcm_button_text2" style "story_type_button"
                    vpgrid id "rewindeme":
                        draggable True
                        cols 12 # rows 6
                        spacing 6
                        transpose False
                        # has hbox # hbox:
                        for adtime in advancedtimerewind:
                            $ lbl = game.hour - adtime
                            if lbl >= 0:
                                textbutton "[lbl]:00":
                                    action [SetVariable("wait_duration",adtime),Hide("advancedtimemenu"),[Return()],ui.callsinnewcontext("rewindtime")]
                                    sensitive adtime <= game.hour
                                    text_style "atcm_button_text2"
                                    text_size 18
                                    style "story_type_button"
        frame style "atcm_title_frame":
            text "FORWARD TO :  " style "cheats_title_frame_text" color "#000000" size 20

        frame style "cheats_frame" xfill True:
            #ysize 169 # 150
            has vbox

            python:
                dayp = game.calendar.day_of_week_name.capitalize()
            textbutton dayp alt "" text_style "atcm_button_text2" style "story_type_button"

            #hbox:
            vpgrid id "forwardmcurrentday":
                draggable True
                cols 12 # rows 6
                # has hbox
                spacing 6
                transpose False
                for adtime2 in advancedtimeforward:
                    $ lbl2 = game.hour + adtime2
                    if lbl2 < 24:
                        textbutton "[lbl2]:00":
                            action [SetVariable("wait_duration",adtime2),Hide("advancedtimemenu"),[Return()],ui.callsinnewcontext("forwardtime")]
                            text_style "atcm_button_text2"
                            text_size 18
                            style "story_type_button"
            textbutton "Next Day" text_style "atcm_button_text2" style "story_type_button"
            vpgrid id "forwardm":
                draggable True
                cols 12 # rows 6
                # has hbox
                spacing 6
                transpose False
                for adtime3 in advancedtimeforward:
                    $ lbl3 = game.hour + adtime3
                    if lbl3 >=24 and lbl3 < 48:
                        $ lbl4 = lbl3 - 24
                        textbutton "{b}[lbl4]:00{/b}":
                            action [SetVariable("wait_duration",adtime3),Hide("advancedtimemenu"),[Return()],ui.callsinnewcontext("forwardtime")]
                            text_style "atcm_button_text2"
                            text_size 18
                            style "story_type_button"
            bar value XScrollValue ("forwardm") ypos 20

        hbox ypos 40 xalign 0.5:
            if game.hour==0:
                textbutton "You can't rewind before 00:00":
                    text_style "atcm_button_text2"
                    style "cheats_button"
            for lrewind in litertime:
                $ lbl5 = game.hour - lrewind
                if lbl5 >= 0:
                    textbutton "-%s h" % lrewind:
                        action [SetVariable("wait_duration",lrewind),Hide("advancedtimemenu"),[Return()],ui.callsinnewcontext("rewindtime")]
                        sensitive lrewind <= game.hour
                        style "story_type_button"
                        xsize 75
            text "{b}  <  >  {/b}" style "cheats_title_frame_text"
            for lforward in liteftime:
                textbutton "+%s h" % lforward:
                    action [SetVariable("wait_duration",lforward),Hide("advancedtimemenu"),[Return()],ui.callsinnewcontext("forwardtime")]
                    style "story_type_button"
                    xsize 75

        textbutton "Close" action [Return()] ypos 80 style "cheats_button" text_xalign 0.5 text_yalign 0.63
