default persistent.entered_name = False
default persistent.gallery_name = "Mike"
default persistent.gallery_lastname = "Seeker"
define config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
define config.exit_replay_transition = Fade(0.5, 0.5, 0.5)

label call_gallery:
    if not persistent.entered_name:
#        $ persistent.gallery_name = renpy.input("{color=#fff}Enter your character's first name:{/color}")
#        $ persistent.gallery_lastname = renpy.input("{color=#fff}Enter your character's last name:{/color}")
        $ sex_choice = "male"
        $ gal_name = persistent.gallery_name
        $ gal_last = persistent.gallery_lastname
        call screen get_galanon_namesurname_screen(gal_name, gal_last, sex_choice)
        $ persistent.entered_name = True
    return

screen get_galanon_namesurname_screen(gal_name, gal_last, sex_choice="male"):
    default gal_name_in = VariableInputValue("gal_name", default=False)
    default gal_last_in = VariableInputValue("gal_last", default=False)

    style_prefix "setup"
    add gui.game_menu_background

    vbox:
        yalign 0.1
        label "‍✍️" style "setup_title" alt ""
        label "CHOOSE YOUR NAME" style "setup_title" alt ""
        text "What is your first name and last name?" alt f"What is your first name and last name? Currently: {gal_name} {gal_last}"

    hbox:
        xfill True
        yalign 1.0
        if sex_choice == "male":
            fixed:
                xsize 523
                ysize 700
                null
            imagebutton:
                xalign 0.75
                auto "gui/male_button_%s.png"
                action None
        else:
            imagebutton:
                xalign 0.25
                auto "gui/female_button_%s.png"
                action None
            fixed:
                xsize 495
                ysize 700
                null

    vbox:
        spacing 20
        yalign 0.50
        hbox:
            text "First Name: " style "setup_name_text" yalign 0.5 alt ""
            button:
                style_prefix "none"
                background Frame("gui/button/choice_idle_background.png", Borders(20, 20, 20, 20))
                selected_background Frame("gui/button/choice_selected_background.png", Borders(20, 20, 20, 20))
                yalign 0.5
                xsize 360
                ysize 40
                action gal_name_in.Toggle()
                alt f"enter first name: {gal_name}"
                tooltip ""
                input:
                    xalign 0.5
                    yalign 0.5
                    color "#ffffff"
                    length 24
                    value gal_name_in
        hbox:
            text "Last Name: " style "setup_name_text" yalign 0.5 alt ""
            button:
                style_prefix "none"
                background Frame("gui/button/choice_idle_background.png", Borders(20, 20, 20, 20))
                selected_background Frame("gui/button/choice_selected_background.png", Borders(20, 20, 20, 20))
                yalign 0.5
                xsize 360
                ysize 40
                action gal_last_in.Toggle()
                alt f"enter last name: {gal_last}"
                tooltip ""
                input:
                    xalign 0.5
                    yalign 0.5
                    color "#ffffff"
                    length 24
                    value gal_last_in

    hbox:
        yalign 1.0
        if renpy.has_label("mc_selection_female"):
            textbutton _("BACK"):
                action Rollback()
                tooltip ""
                style "game_menu_return_button"
                keysym ('K_RETURN', 'K_KP_ENTER')
        else:
            frame style "empty" xysize (315, 39)
        textbutton _("CONTINUE") action [SetVariable("persistent.gallery_name", gal_name), SetVariable("persistent.gallery_lastname", gal_last), Return] tooltip "" style "game_menu_return_button" keysym ('K_RETURN')

init 969 python:
    # config.developer = True
    config.console = True
    persistent._console_short = False

#screen escape_menu:
#    key "K_ESCAPE" action Hide("escape_menu")
#    key "mouseup_3" action Hide("escape_menu")
#    modal True
#    frame:
#        minimum 560,265
#        maximum 560,265
#        background "ui/Vajsko/prompt/prompt_box.png"
#        align 0.5,0.5
#        has vbox:
#            spacing 5
#            xalign 0.5
#            yalign 0.5
#        textbutton "RESUME" action Hide("escape_menu") style "esc_button"
#        if not main_menu and not _in_replay:
#            textbutton "{b}Scene Gallery{/b}" action [ui.callsinnewcontext("call_gallery"), ShowMenu("lain_gallery")] style "esc_button"
#        textbutton "MAIN MENU" action MainMenu(confirm=True) style "esc_button"
#        textbutton "LOAD" action Show("load") style "esc_button"
#        textbutton "SAVE" action Show("save") style "esc_button"
#        textbutton "OPTIONS" action Show("preferences") style "esc_button"
#        textbutton "QUIT" action Quit(confirm=True) style "esc_button"

#screen main_menu():
#    vbox:
#        align (0.97, 0.04)
#        style_prefix "cheats"
#        xsize 320
#        textbutton "LAIN'S SCENE GALLERY" action [ui.callsinnewcontext("call_gallery"), ShowMenu("lain_gallery")] text_xalign 0.5

#screen preferences():
#    if _in_replay:
#        vbox:
#            align (0.9, 0.04)
#            style_prefix "cheats"
#            xsize 320
#            textbutton "END REPLAY" action EndReplay(confirm=True) text_xalign 0.5
