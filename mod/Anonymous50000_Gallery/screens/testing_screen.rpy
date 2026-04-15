screen gallery_anonymous50000_test():
    tag menu

    # $ Anonymous50000_output.debugPrint("Characters store address:")
    # $ Anonymous50000_output.debugPrint(Anonymous50000_var.getGirls())

    add "mod/images/gallery.webp"

    $ import re

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        align (0.5, 0.1)

        hbox:
            text "Dress your doll!" size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "          "
            text "          "
            textbutton "Background (Lag~9s)" action ShowMenu("gallery_anonymous50000_background_chooser") style "story_type_button"

        vpgrid id "gallery_anonymous50000_test":
            xmaximum 1100
            ysize config.screen_height - 40
            ypos 50
            cols 6
            # rows 6
            spacing 10
            transpose True # False

            for girl in Anonymous50000_var.getGirls():
                # $ male = False
                $ matches = re.findall(r"dwayne|danny|jack|master|mike|ryan|scottie|victor|shawn|dylan", girl)
                if not matches:
                    textbutton girl action [SetVariable("Anonymous50000_var.gallery_anonymous50000_test_selected_char", girl), Jump("gallery_anonymous50000_test_clothes_for_char")] xsize 120 style "story_type_button"

        text "Warning! Crossdressing guys version! Not All Clothing is Fashion. Missing!" ypos 280 size 24 outlines [(1, "#FF0000")] color "#ffffff"

        # ToDo fix
        vpgrid id "gallery_anonymous50000_test_male":
            xmaximum 1100
            ysize config.screen_height - 40
            ypos 330
            cols 6
            # rows 2
            spacing 10
            transpose False # True

            for girl in Anonymous50000_var.getGirls():
                $ male = True
                if (re.findall(r"dwayne|danny|jack|master|mike|ryan|scottie|victor|shawn|dylan", girl)):
                    textbutton girl action [SetVariable("Anonymous50000_var.gallery_anonymous50000_test_selected_char", girl), Jump("gallery_anonymous50000_test_clothes_for_char")] xsize 100 style "story_type_button"

        text "          "
        text "          "
        text "Change Your doll's appearance!" ypos 420 size 24 outlines [(1, "#FF0000")] color "#ffffff"
        text "          "
        text "          "

        vpgrid id "lain_test":
            xmaximum 1100
            ysize config.screen_height - 40
            ypos 480
            cols 8
            #rows 2
            #transpose True
            # rows 6
            spacing 10
            transpose False

            textbutton "aletta" action [SetVariable("config.enter_replay_transition", None), Replay("gal_aletta_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "alexis" action [SetVariable("config.enter_replay_transition", None), Replay("gal_alexis_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "anna" action [SetVariable("config.enter_replay_transition", None), Replay("gal_anna_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "audrey" action [SetVariable("config.enter_replay_transition", None), Replay("gal_audrey_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "bree" action [SetVariable("config.enter_replay_transition", None), Replay("gal_bree_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "cassidy" action [SetVariable("config.enter_replay_transition", None), Replay("gal_cassidy_settings", locked=False)] xsize 120 style "story_type_button"
            textbutton "hanna" action [SetVariable("config.enter_replay_transition", None), Replay("gal_hanna_settings", locked=False)] xsize 100 style "story_type_button"

            textbutton "amy" action [SetVariable("config.enter_replay_transition", None), Replay("gal_amy_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "angela" action [SetVariable("config.enter_replay_transition", None), Replay("gal_angela_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "ayesha" action [SetVariable("config.enter_replay_transition", None), Replay("gal_ayesha_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "camila" action [SetVariable("config.enter_replay_transition", None), Replay("gal_camila_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "cherie" action [SetVariable("config.enter_replay_transition", None), Replay("gal_cherie_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "emma" action [SetVariable("config.enter_replay_transition", None), Replay("gal_emma_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "harmony" action [SetVariable("config.enter_replay_transition", None), Replay("gal_harmony_settings", locked=False)] xsize 120 style "story_type_button"
            textbutton "kat" action [SetVariable("config.enter_replay_transition", None), Replay("gal_kat_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "kleio" action [SetVariable("config.enter_replay_transition", None), Replay("gal_kleio_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "kylie" action [SetVariable("config.enter_replay_transition", None), Replay("gal_kylie_settings", locked=False)] xsize 110 style "story_type_button"
            textbutton "lavish" action [SetVariable("config.enter_replay_transition", None), Replay("gal_lavish_settings", locked=False)] xsize 120 style "story_type_button"
            textbutton "lexi" action [SetVariable("config.enter_replay_transition", None), Replay("gal_lexi_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "minami" action [SetVariable("config.enter_replay_transition", None), Replay("gal_minami_settings", locked=False)] xsize 120 style "story_type_button"
            textbutton "morgan" action [SetVariable("config.enter_replay_transition", None), Replay("gal_morgan_settings", locked=False)] xsize 120 style "story_type_button"
            textbutton "palla" action [SetVariable("config.enter_replay_transition", None), Replay("gal_palla_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "reona" action [SetVariable("config.enter_replay_transition", None), Replay("gal_reona_settings", locked=False)] xsize 110 style "story_type_button"
            textbutton "samantha" action [SetVariable("config.enter_replay_transition", None), Replay("gal_samantha_settings", locked=False)] xsize 120 style "story_type_button"
            textbutton "sasha" action [SetVariable("config.enter_replay_transition", None), Replay("gal_sasha_settings", locked=False)] xsize 100 style "story_type_button"
            textbutton "shiori" action [SetVariable("config.enter_replay_transition", None), Replay("gal_shiori_settings", locked=False)] xsize 100 style "story_type_button"
            # textbutton "violaine" action [SetVariable("config.enter_replay_transition", None), Replay("gal_aletta_settings", locked=False)] xsize 120 style "story_type_button"

    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main")] tooltip ""
