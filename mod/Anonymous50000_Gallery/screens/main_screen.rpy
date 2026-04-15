# init gallery screen
screen gallery_anonymous50000_main():
    tag menu
    $ Anonymous50000_var.gallery_anonymous50000_last_seen_screen = "gallery_anonymous50000_main"

    frame:
        background "mod/images/gallery.webp"
        has side ("t c r")
        button style "return_arrow_button" action [SetVariable("GALLERY_MODE", False), Function(Anonymous50000_gallery_player.endReplayValue), ShowMenu("main_menu"), Function(renpy.save_persistent)] tooltip ""

        viewport id "gallery_anonymous50000_main":
            draggable True
            mousewheel True

            hbox:
                vbox:
                    pos 40, -10
                    text "Warning! This gallery is in an experimental state.\nBackUp your save first!" size 24 outlines [(1, "#FF0000")] color "#ffffff"
                    textbutton "List of characters with playable scenes" action ShowMenu("cur_char_key_sort") style "story_type_button"
                    hbox:
                        textbutton "Gallery From The Game (Ignore Error At End) static" action Call("gallery_anonymous50000_game_gallery") style "story_type_button"
                        text "        "
                        if persistent.start_plus == True:
                            textbutton "{color=#00ff00}Disable Start Plus{/color}" action ToggleVariable("persistent.start_plus") style "story_type_button"
                        else:
                            textbutton "{color=#f00}Enable Start Plus{/color}" action ToggleVariable("persistent.start_plus") style "story_type_button"
                    textbutton "Lain's Scene Gallery" action [ui.callsinnewcontext("call_gallery"), ShowMenu("lain_gallery")] style "story_type_button"
                    text " "

                    text "Warning: Proceed With Caution!!" size 24 outlines [(1, "#FF0000")] color "#ffffff"
                    hbox:
                        textbutton "Mod Settings" action ShowMenu("gallery_anonymous50000_mod_settings") style "story_type_button"
                        text "        "
                        text "        "
                        textbutton "Game Settings" action ShowMenu("gallery_anonymous50000_settings_game") style "story_type_button"
                    text " "
                    hbox:
                        textbutton "Hero Settings" action ShowMenu("gallery_anonymous50000_settings_hero") style "story_type_button"
                        text "         "
                        text "        "
                        textbutton "Characters Settings" action ShowMenu("characters_settings_test") style "story_type_button"
                    text " "

                    text "This took a long time to elaborate." size 24 outlines [(1, "#FF0000")] color "#ffffff"
                    textbutton "Search only in the gallery" action ShowMenu("filterme","1") style "story_type_button"
                    textbutton "Search All except what is already in the Gallery" action ShowMenu("filterme","2") style "story_type_button"
                    textbutton "Search All" action ShowMenu("filterme","3") style "story_type_button"
                    text " "

                    text "This NOT work with all room.id." size 24 outlines [(1, "#FF0000")] color "#ffffff"
                    textbutton "See All Label" action ShowMenu("gallery_anonymous50000_scene_all") style "story_type_button"
                    textbutton "Test and Debug characters and scenes" action ShowMenu("gallery_anonymous50000_test") style "story_type_button"

            frame align (0.98, 0.97):
                background "#000000"
                has vbox
                text "Mr Who are proud to present a MOD for\nLove & Sex Second Base By Andrealphus" font "exo2_light" size 14 outlines [(1, "#FF0000")] color "#ffffff"
                text "Based on Advanced Time Controls Mod +\nUI Cheats + Cheat Enabler by clvngs" font "exo2_light" size 14 color "#ffffff"
                text "and Gallery Mod By Anonymous50000\ninspired by Lain's Mod with the fix and" font "exo2_light" size 14 color "#ffffff"
                text "help of DGM, NCV26, peters_99, BakaHu," font "exo2_light" size 14 color "#ffffff"
                text "godoftheearth (He has his own branch\n along with Chinese translation)," font "exo2_light" size 14 color "#ffffff"
                text "Veldzik, Bobzx, leafly_, _ticlock_, MrAlex70, \nIlovekatz19 (command-line master)," font "exo2_light" size 14 color "#ffffff"
                text "Dahns, anne O nymous, Tehemai, Tiffa Adill," font "exo2_light" size 14 color "#ffffff"
                text "(KuerbisVakuum and GPTs), antonymorato \nnight99899 (Bree Maid-Gamer), Jonson," font "exo2_light" size 14 color "#ffffff"
                text "Bradd D, and ALL WHO ARE NOT LiSTED,\nWELL YOU KNOW FOR SHURE WHO YOU ARE!" font "exo2_light" size 14 color "#ffffff"
                text "GREETS @F95Zone.com FOR ALL THE NiCE YEARS!!" font "exo2_light" size 14 color "#ffffff"
        vbar value YScrollValue("gallery_anonymous50000_main")
