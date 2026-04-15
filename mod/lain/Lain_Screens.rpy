screen lain_gallery():
    tag menu
    modal True
    add "mod/images/lain/8.png"
    text "Lain's Scene Gallery" style "title"
    imagebutton pos (0, 0) idle "mod/images/lain/btn_idle.png" action [SetField(persistent, "entered_name", False), Return()]
    # frame style "supportbtn_outline":
    #    has frame style "supportbtn_main"
    #    text "Support me" style "btn_text"
    #    imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action OpenURL("https://www.patreon.com/maimlain/overview")
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Return()

    style_prefix "walk_menu"

    vbox pos (96, 228):
        imagebutton:
            action Show("aletta_p1")
            idle Transform("mod/images/lain/thumbs/thumb_aletta.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_aletta.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Aletta"
    vbox pos (381, 228):
        imagebutton:
            action Show("alexis_p1")
            idle Transform("mod/images/lain/thumbs/thumb_alexis.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_alexis.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Alexis"
    vbox pos (664, 228):
        imagebutton:
            action Show("anna_p1")
            idle Transform("mod/images/lain/thumbs/thumb_anna.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_anna.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Anna"
    vbox pos (949, 228):
        imagebutton:
            action Show("audrey_p1")
            idle Transform("mod/images/lain/thumbs/thumb_audrey.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_audrey.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Audrey"

    vbox pos (96, 463):
        imagebutton:
            action Show("bree_p1")
            idle Transform("mod/images/lain/thumbs/thumb_bree.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_bree.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Bree"
    vbox pos (381, 463):
        imagebutton:
            action Show("cassidy_p1")
            idle Transform("mod/images/lain/thumbs/thumb_cassidy.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_cassidy.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Cassidy"
    vbox pos (664, 463):
        imagebutton:
            action Show("emma_p1")
            idle Transform("mod/images/lain/thumbs/thumb_emma.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_emma.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Emma"
    vbox pos (949, 463):
        imagebutton:
            action Show("hanna_p1")
            idle Transform("mod/images/lain/thumbs/thumb_hanna.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/thumb_hanna.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "Hanna"

screen aletta_p1():
    tag menu
    modal True
    add "mod/images/lain/5.png"
    text "Aletta Scenes" style "title"
    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_aletta_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")

    style_prefix "walk_menu"

    imagebutton pos (96, 228):
        action Replay("gal_aletta_event_03b", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_aletta_event_03b.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_aletta_event_03b.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (381, 228):
        action Replay("gal_aletta_event_04", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_aletta_event_04.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_aletta_event_04.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (664, 228):
        action Replay("gal_aletta_event_05b", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_aletta_event_05b.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_aletta_event_05b.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (949, 228):
        action Replay("gal_aletta_fuck_date", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_aletta_fuck_date.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_aletta_fuck_date.webp", im.matrix.brightness(0.12)), zoom=0.184)

    vbox pos (96, 463):
        imagebutton:
            action Replay("gal_aletta_spanking_start", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_aletta_spanking_start.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_aletta_spanking_start.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

screen alexis_p1():
    tag menu
    modal True
    add "mod/images/lain/4.png"
    text "Alexis Scenes" style "title"

    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_alexis_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")

    style_prefix "walk_menu"

    vbox pos (96, 228):
        imagebutton:
            action Replay("gal_alexis_fuck_date", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_alexis_fuck_date.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_alexis_fuck_date.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"
    imagebutton pos (381, 228):
        action Replay("gal_alexis_event_02", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_alexis_event_02.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_alexis_event_02.webp", im.matrix.brightness(0.12)), zoom=0.184)
    vbox pos (664, 228):
        imagebutton:
            action Replay("gal_alexis_event_03", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_alexis_event_03.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_alexis_event_03.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"
    vbox pos (949, 228):
        imagebutton:
            action Replay("gal_alexis_event_04", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_alexis_event_04.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_alexis_event_04.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

screen anna_p1():
    tag menu
    modal True
    add "mod/images/lain/1.png"
    text "Anna Scenes" style "title"

    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_anna_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")

    style_prefix "walk_menu"

    vbox pos (96, 228):
        imagebutton:
            action Replay("gal_anna_fuck_date", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_anna_fuck_date.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_anna_fuck_date.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

screen audrey_p1():
    tag menu
    modal True
    add "mod/images/lain/5.png"
    text "Audrey Scenes" style "title"

    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_audrey_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")

    style_prefix "walk_menu"

    imagebutton pos (96, 228):
        action Replay("gal_audrey_fuck_date", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_audrey_fuck_date.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_audrey_fuck_date.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (381, 228):
        action Replay("gal_audrey_event_05", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_audrey_event_05.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_audrey_event_05.webp", im.matrix.brightness(0.12)), zoom=0.184)
    vbox pos (664, 228):
        imagebutton:
            action Replay("gal_audrey_event_06", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_audrey_event_06.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_audrey_event_06.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"
    vbox pos (949, 228):
        imagebutton:
            action Replay("gal_audrey_spanking_1", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_audrey_spanking_1.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_audrey_spanking_1.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

    vbox pos (96, 463):
        imagebutton:
            action Replay("gal_audrey_spanking_2", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_audrey_spanking_2.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_audrey_spanking_2.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

screen bree_p1():
    tag menu
    modal True
    add "mod/images/lain/8.png"
    text "Bree Scenes - Page 1" style "title"

    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_bree_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")
    frame style "nextbtn_outline":
        has frame style "backbtn_main"
        text "Next" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("bree_p2")

    style_prefix "walk_menu"

    imagebutton pos (96, 228):
        action Replay("gal_bree_tv", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_bree_tv.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_tv.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (381, 228):
        action Replay("gal_bree_fuck_date", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_bree_fuck_date.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_fuck_date.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (664, 228):
        action Replay("gal_bree_event_bowsette", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_bree_event_bowsette.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_event_bowsette.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (949, 228):
        action Replay("gal_bree_pool_throat", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_bree_pool_throat.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_pool_throat.webp", im.matrix.brightness(0.12)), zoom=0.184)

    imagebutton pos (96, 463):
        action Replay("gal_bree_fuck_bathroom", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_bree_fuck_bathroom.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_fuck_bathroom.webp", im.matrix.brightness(0.12)), zoom=0.184)
    vbox pos (381, 463):
        imagebutton:
            action Replay("gal_bree_masturbation", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_bree_masturbation.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_masturbation.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"
    vbox pos (664, 463):
        imagebutton:
            action Replay("gal_bree_shower_BJ", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_bree_shower_BJ.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_shower_BJ.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"
    vbox pos (949, 463):
        imagebutton:
            action Replay("gal_bree_fuck_date_beach", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_bree_fuck_date_beach.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_fuck_date_beach.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

screen bree_p2():
    tag menu
    modal True
    add "mod/images/lain/3.png"
    text "Bree Scenes - Page 2" style "title"

    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_bree_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")
    frame style "nextbtn_outline":
        has frame style "backbtn_main"
        text "Prev" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("bree_p1")

    style_prefix "walk_menu"

    imagebutton pos (96, 228):
        action Replay("gal_bree_sasha_threesome", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_bree_sasha_threesome.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_sasha_threesome.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (381, 228):
        action Replay("gal_breeSasha_shower_ffm", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_breeSasha_shower_ffm.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_breeSasha_shower_ffm.webp", im.matrix.brightness(0.12)), zoom=0.184)
    vbox pos (664, 228):
        imagebutton:
            action Replay("gal_bree_sasha_threesome_2", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_bree_sasha_threesome_2.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_bree_sasha_threesome_2.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

screen cassidy_p1():
    tag menu
    modal True
    add "mod/images/lain/3.png"
    text "Cassidy Scenes" style "title"

    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_cassidy_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")

    style_prefix "walk_menu"

    vbox pos (96, 228):
        imagebutton:
            action Replay("gal_cassidy_fuck_date", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_cassidy_fuck_date.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_cassidy_fuck_date.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"
    vbox pos (381, 228):
        imagebutton:
            action Replay("gal_cassidy_first_dom", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_cassidy_first_dom.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_cassidy_first_dom.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"
    vbox pos (664, 228):
        imagebutton:
            action Replay("gal_cassidy_dom_oral", locked=False)
            idle Transform("mod/images/lain/thumbs/gal_cassidy_dom_oral.webp", zoom=0.184)
            hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_cassidy_dom_oral.webp", im.matrix.brightness(0.12)), zoom=0.184)
        text "New!"

screen emma_p1():
    tag menu
    modal True
    add "mod/images/lain/1.png"
    text "Emma Scenes" style "title"

    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")

    style_prefix "walk_menu"

    imagebutton pos (96, 228):
        action Replay("gal_emma_dream_02", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_emma_dream_02.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_emma_dream_02.webp", im.matrix.brightness(0.12)), zoom=0.184)

screen hanna_p1():
    tag menu
    modal True
    add "mod/images/lain/3.png"
    text "Hanna Scenes" style "title"

    frame style "supportbtn_outline":
        has frame style "supportbtn_main"
        text "SETTINGS" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/supportbtn_%s.png" action [SetVariable("config.enter_replay_transition", None), Replay("gal_hanna_settings", locked=False)]
    frame style "backbtn_outline":
        has frame style "backbtn_main"
        text "Back" style "btn_text"
        imagebutton align (0.5, 0.5) auto "mod/images/lain/btn_%s.png" action Show("lain_gallery")

    style_prefix "walk_menu"

    imagebutton pos (96, 228):
        action Replay("gal_hanna_masturbate", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_hanna_masturbate.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_hanna_masturbate.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (381, 228):
        action Replay("gal_hanna_event_03", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_hanna_event_03.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_hanna_event_03.webp", im.matrix.brightness(0.12)), zoom=0.184)
    imagebutton pos (664, 228):
        action Replay("gal_hanna_fuck_date", locked=False)
        idle Transform("mod/images/lain/thumbs/gal_hanna_fuck_date.webp", zoom=0.184)
        hover Transform(im.MatrixColor("mod/images/lain/thumbs/gal_hanna_fuck_date.webp", im.matrix.brightness(0.12)), zoom=0.184)

