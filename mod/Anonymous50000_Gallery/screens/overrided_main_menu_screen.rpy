########copied main menu#########################################################################
screen main_menu_generic():
    tag menu
    variant "modded_screen"
    add "gui/main/mainmenu_bg.png"
    if not is_sub_screen():
        frame style "empty":
            style_prefix "main_menu"
            xalign 0.5
            yalign 0.97

            has vbox
            if persistent.start_plus:
                textbutton "+START+" action Start("start_plus") default_focus (2 if check_controller() else 0)
            textbutton "START" action Start() default_focus check_controller()
            textbutton "LOAD" action ShowMenu("load")
            null height 20
            textbutton "OPTION" action ShowMenu("preferences")
            textbutton "GALLERY" action ShowMenu("gallery_anonymous50000_main")
            textbutton "CONTROLS" action ShowMenu("help")
            textbutton "ABOUT" action ShowMenu("credits")
            null height 20
            textbutton "QUIT" action Quit()

        imagebutton auto "gui/patreon_button_%s.png" action OpenURL("https://www.patreon.com/Andrealphus") xalign 0.02 yalign 0.05 alt "Patreon"
        textbutton "Report Bug" action OpenURL("https://discord.com/channels/392691429840781315/481382104802918400") style "bug_button" xalign 0.02 yalign 0.98
        vbox:
            style_prefix "information_panel"
            xalign 1.0
            yalign 0.98
            spacing 2
            # if not all([dlc_version == config.version for dlc_version in DLCS.values()]):
            #    textbutton "⚠️ Mismatch DLC version":
            #        text_idle_color "#ea6383"
            #        action ShowMenu("credits")
            # $ new_version = updater.UpdateVersion(update_url, allow_empty=True)
            # if new_version and new_version > config.version:
            #    if renpy.windows:
            #        textbutton "Update to latest version":
            #            text_idle_color "#eaca63"
            #            action OpenURL("https://portal.andrealphusgames.com")
            #    else:
            #        if not demo:
            #            textbutton "Update to latest version":
            #                  text_idle_color "#eaca63"
            #                 action ShowMenu("download_from_provider")
            #        else:
            #             textbutton "Update to latest version":
            #                  text_idle_color "#eaca63"
            #                 action ShowMenu("update_demo")

            if gui.show_name:
                $ te = "[config.version]" + ("-demo" if demo else "-weekly" if weekly else "")
                hbox:
                    align (0.8, 0.97)
                    spacing 5
                    text te:
                        align (0.5, 0.5)
                        size 18
                        font "exo2_light"
                        color "#ffffff"
                        alt f'Love and Sex: Second Base main menu. version: {te}.'
                    textbutton "📄" action ShowMenu("changelog") align (0.5, 0.5) style "bug_button"
return
#################################################################################################
label powwahpl0x:
    python:
        for room_boom in Room.all():
            if Room.find(room_boom) is not None:
                Room.find(room_boom).unhide()
        for person in Person.all():
            if person is not None:
                for attr in person.get_attributes():
                    attr.val = attr.max
                person.love.max = 200
                person.sub.max = 100
                person.love = 200 # if person.love is not None:
                person.sub = 100
                notIn=True
                if str(hero.gender) == "female" and str(person.id) == "bree": # str(game.room) == "amusmentpark" and Info :  Forced: only male
                    notIn=False
                elif str(hero.gender) == "male" and str(person.id) == "danny": # Exception: .
                    notIn=False
                elif str(person.id) == "dylan": # Exception: Imagebutton does not have a idle image. (auto='button_dylan %s').
                    notIn=False
                elif str(hero.gender) == "male" and str(person.id) == "dwayne": 
                    notIn=False
                elif str(hero.gender) == "male" and str(person.id) == "mike": # Info :  Forced: only female
                    notIn=False
                elif str(hero.gender) == "male" and str(person.id) == "master": 
                    notIn=False
                elif str(hero.gender) == "male" and str(person.id) == "ryan": 
                    notIn=False
                elif str(person.id) == "shawn": # str(game.room) == "beach" and
                    notIn=False
                elif str(person.id) == "victor":
                    notIn=False
                elif str(person.id) == "violaine":
                    notIn=False
                if (notIn):
                    person.unhide()
                    hero.smartphone_contacts.clear()
                    hero.smartphone_contacts = ['aletta', 'alexis', 'angela', 'anna', 'audrey', 'ayesha', 'camila', 'cassidy', 'cherie', 'emma', 'hanna', 'harmony', 'kleio', 'kylie', 'lavish', 'lexi', 'minami', 'morgan', 'palla', 'samantha', 'sasha', 'shiori', 'amy', 'kat', 'reona']
## female                        # hero.smartphone_contacts = ['aletta', 'alexis', 'amy', 'angela', 'anna', 'audrey', 'ayesha', 'bree', 'camila', 'cassidy', 'cherie', 'dwayne', 'emma', 'hanna', 'harmony', 'jack', 'kat', 'kleio', 'kylie', 'lavish', 'lexi', 'master', 'mike', 'minami', 'morgan', 'palla', 'reona', 'samantha', 'sasha', 'scottie', 'shawn', 'shiori', 'victor')
    $ kylie.yandere.max = 90
    $ minami.siscon.max = 100
    $ reona.purity.max = 20
    $ kylie.yandere = 90
    $ minami.siscon = 100
    $ reona.purity = 20
    # $ Room.find("bedroom5").unhide() # $ Room.find("attic").hide()
    call amy_event_07_date # (appointment=None)
    call ayesha_event_03b
    call ayesha_hanna_showdown
    call best_customer_service
    call bree_event_07b
    call bree_kat_threesome
    call bree_sasha_request
    call camila_kylie_propose_male
    call cassidy_bitchy_harem
    call criminal_harem_event_01
    call electronic_harem_event_01
    $ DONE['electronic_harem_event_01'] = 69
    call electronic_harem_event_02
    call emma_samantha_showdown
    $ renpy.scene()
    call hanna_event_02
    call harmony_lexi_showdown
    call introduce_sam_to_girls
    call jealous_threesome # (appointment=None)
    call kleioannafoursome(None)
    $ renpy.scene()
    call kleio_anna_showdown
    $ renpy.scene()
    call kylie_attack_ayesha
    call lexi_moving_in
    call metal_harem_event_01_b
    call minami_event_01
    call minami_event_02
    call minami_event_03
    call morgan_kleio_event_03
    $ renpy.scene()
    call office_aletta_audrey_lavish_shiori_showdown
    $ renpy.scene()
    call office_audrey_lavish_shiori_showdown
    $ renpy.scene()
    call office_audrey_shiori_showdown
    $ renpy.scene()
    call palla_audrey_date_areyoumad
    call petite_harem_event_03
    call sasha_band_event_01
    call science_project_03
    call thot_harem_event_04
    call thot_harem_event_05 # (appointment=None)
    $ renpy.scene()
    call whore_harem_event_06
    call whore_harem_event_07
    $ Harem.join_by_name("band", "amy", "kleio", "anna", "sasha")
    $ Harem.join_by_name("band", "sasha", "kleio", "anna", "amy")
    $ Harem.join_by_name("bitchy", "audrey", "palla", "cassidy")
    $ Harem.join_by_name("bitchy", "audrey", "palla", "cassidy")
    $ Harem.join_by_name("college", "anna", "bree")
    $ Harem.join_by_name("college", "anna", "bree")
    $ Harem.join_by_name("criminal", "camila", "lexi")
    $ Harem.join_by_name("electronic", "amy", "shawn")
    $ Harem.join_by_name("exclusive_fan", "jack", "kat")
    $ Harem.join_by_name("fashion", "palla", "sasha")
    $ Harem.join_by_name("friendly", "emma", "samantha")#
    $ Harem.join_by_name("goodevil", "harmony", "lexi")
    $ Harem.join_by_name("goth", "amy")
    $ Harem.join_by_name("home", "bree", "sasha", "lexi", "minami", "samantha")
    $ Harem.join_by_name("jail", "camila", "kylie")
    $ Harem.join_by_name("jealous", "audrey", "sasha")
    $ Harem.join_by_name("metal", "sasha", "scottie")
    $ Harem.join_by_name("office", "aletta", "audrey", "lavish", "shiori")
    $ Harem.join_by_name("petite", "anna", "emma", "kat")
    $ Harem.join_by_name("pixie", "kleio", "morgan")
    $ Harem.join_by_name("sporty", "ayesha", "hanna")
    $ Harem.join_by_name("taming", "ayesha", "kylie")
    $ Harem.join_by_name("thot", "alexis", "reona", "audrey")
    $ Harem.join_by_name("whore", "lexi", "reona")
    return
#################################################################################################
screen main_menu_steam():
    tag menu
    variant "modded_screen"
    add "gui/main/mainmenu_bg.png"
    window:
        style_prefix "main_menu"
        xalign 0.5
        yalign 0.97
        if not is_sub_screen():
            vbox:
                if persistent.start_plus:
                    textbutton "+START+" action Start("start_plus") default_focus (2 if check_controller() else 0)
                textbutton "START" action Start() default_focus check_controller()
                textbutton "LOAD" action ShowMenu("load")
                null height 20
                textbutton "OPTION" action ShowMenu("preferences")
                textbutton "GALLERY" action ShowMenu("gallery_anonymous50000_main")
                textbutton "CONTROLS" action ShowMenu("help")
                textbutton "ABOUT" action ShowMenu("credits")
                null height 20
                textbutton "QUIT" action Quit()

    if gui.show_name:
        $ te = "[config.version]" + ("-demo" if demo else "-weekly" if weekly else "")
        hbox:
            align (0.8, 0.97)
            spacing 5
            text te:
                align (0.5, 0.5)
                size 18
                font "exo2_light"
                color "#ffffff"
                alt f'Love and Sex: Second Base main menu. version: {te}.'
            textbutton "📄" action ShowMenu("changelog") align (0.5, 0.5) style "bug_button"
#################################################################################################
return
