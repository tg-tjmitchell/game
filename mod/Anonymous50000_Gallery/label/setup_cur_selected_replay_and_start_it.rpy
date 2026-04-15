label gallery_anonymous50000_setup_char_settings:
    $ p = "s"
    #TODO exec is really sad but not found other way
    python:
        Anonymous50000_gallery_player.prepareReplayValue()
    return

label gallery_anonymous50000_setup_game:
    $ game = Game()
    $ DONE = {}
    $ DONE_HOUR = []

    $ game.hour = Anonymous50000_var.gallery_anonymous50000_chars["game"]["hour"]
    $ game.season = Anonymous50000_var.gallery_anonymous50000_chars["game"]["season"]

    $ HIDE_UI = False

    return

label gallery_anonymous50000_end_replay:
    $ gallery_anonymous50000_revert_patch_functions()
    if persistent._hasattr("notifications"):
        $ persistent.notifications = persitempnotifications
    if persistent._hasattr("bear_attack"): # yesno
        $ persistent.bear_attack = persitempbear_attack
    if persistent._hasattr("bird_attack"):
        $ persistent.bird_attack = persitempbird_attack
    if persistent._hasattr("charm"):
        $ persistent.charm = persitempcharm
    if persistent._hasattr("difficulty"):
        $ persistent.difficulty = persitempdifficulty
    if persistent._hasattr("dog_attack"):
        $ persistent.dog_attack = persitempdog_attack
    if persistent._hasattr("fitness"):
        $ persistent.fitness = persitempfitness
    if persistent._hasattr("knowledge"):
        $ persistent.knowledge = persitempknowledge
    if persistent._hasattr("last_mc_female_name"):
        $ persistent.last_mc_female_name = persitemplast_mc_female_name
    if persistent._hasattr("last_mc_male_name"):
        $ persistent.last_mc_male_name = persitemplast_mc_male_name
    if persistent._hasattr("money"):
        $ persistent.money = persitempmoney
    if persistent._hasattr("mute_characters"):
        $ persistent.mute_characters = persitempmute_characters
    if persistent._hasattr("pregnancy_end"):
        $ persistent.pregnancy_end = persitemppregnancy_end
    if persistent._hasattr("pregnancy_notification"):
        $ persistent.pregnancy_notification = persitemppregnancy_notification
    if persistent._hasattr("room_display"):
        $ persistent.room_display = persitemproom_display
    if persistent._hasattr("sexperience"):
        $ persistent.sexperience = persitempsexperience
    if persistent._hasattr("shark_attack"):
        $ persistent.shark_attack = persitempshark_attack
    if persistent._hasattr("start_plus"):
        $ persistent.start_plus = persitempstart_plus
    if persistent.talk_subjects:    #python:
        $ persistent.talk_subjects = [elem for elem in persitemptalk_subjects]
    if persistent.skills:
        $ persistent.skills = copy.deepcopy(persitempskills)
    $ persitempvalzer = False
    $ renpy.save_persistent()
    return

label replay_this_label_with_settings():
    call gallery_anonymous50000_setup

    $ renpy.call(Anonymous50000_var.gallery_anonymous50000_replay_label_name)

    call gallery_anonymous50000_end_replay
    $ renpy.end_replay()
    return

 ######################Original Code
#                vbox:
#                    xfill True
#                    textbutton "Casual outfit":
#                        action [
#                                ToggleScreenVariable("submenu", "casual", None),
#                                SetScreenVariable("shown_attributes", {"casual"})
#                                ]
#                        hovered If(not submenu, SetScreenVariable("shown_attributes", {"casual"}))
########################
#                if submenu == "casual":
#                    vbox:
#                        xfill True
#                        textbutton "Collar":
#                            action [
#                                    ToggleScreenVariable("submenu1", "collar", None)
#                                    ]
#                    if submenu1 == "collar":
#                        vbox:
#                            textbutton "Remove your collar":
#                                xpos 0.10
#                                action [
#                                        SetField(shown_npc, "flags.collared", False),
#                                        SetScreenVariable("shown_attributes", {})
#                                        ]
#                                hovered [
#                                        SetScreenVariable("shown_attributes", {"-collar"})
#                                        ]
#                                selected not shown_npc.flags.collared
########################
#                if shown_npc.flags.giftsexy_dress or shown_npc.flags.giftslutty_dress:
#                    vbox:
#                        xfill True
#                        textbutton "Date outfit":
#                            action [
#                #                    ToggleScreenVariable("submenu", "date", None),
#                #                    SetScreenVariable("shown_attributes", {"date"})
#                #                    ]
#                            hovered If(not submenu, SetScreenVariable("shown_attributes", {"date"}))
#                    if submenu == "date":
#                        vbox:
#                            style_prefix "appearance_submenu_items"
#                            xfill True
#                            textbutton "Date":
#                #                xpos 0.10
#                #                action [
#                #                        SetField(shown_npc, "flags.sexydate", False),
#                #                        SetField(shown_npc, "flags.sluttydate", False),
#                #                        SetScreenVariable("shown_attributes", {"casual_date"})
#                #                        ]
#                #                selected not(shown_npc.flags.sexydate or shown_npc.flags.sluttydate)
#                #                hovered [
#                #                        SetScreenVariable("shown_attributes", {"casual_date"})
#                #                        ]
#                            if shown_npc.flags.giftsexy_dress:
#                #                textbutton "Sexy date":
#                #                    xpos 0.10
#                #                    action [
#                #                            SetField(shown_npc, "flags.sexydate", True),
#                #                            SetField(shown_npc, "flags.sluttydate", False),
#                #                            SetScreenVariable("shown_attributes", {"date"})
#                #                            ]
#                #                    selected shown_npc.flags.sexydate
#                #                    hovered [
#                #                            SetScreenVariable("shown_attributes", {"sexydate"})
#                #                            ]
#                            if shown_npc.flags.giftslutty_dress:
#                #                textbutton "Slutty date":
#                #                    xpos 0.10
#                #                    action [
#                #                            SetField(shown_npc, "flags.sexydate", False),
#                #                            SetField(shown_npc, "flags.sluttydate", True),
#                #                            SetScreenVariable("shown_attributes", {"date"})
#                #                            ]
#                #                    hovered [SetScreenVariable("shown_attributes", {"sluttydate"})]
#                #                    selected shown_npc.flags.sluttydate

#                if shown_npc.flags.giftsexy_swimsuit or shown_npc.flags.giftslutty_swimsuit:
#                    vbox:
#                        xfill True
#                        textbutton "Swimsuit outfit":
#                            action [
#                #                    ToggleScreenVariable("submenu", "swimsuit", None),
#                #                    SetScreenVariable("shown_attributes", {"swimsuit"})
#                #                    ]
#                            hovered If(not submenu, SetScreenVariable("shown_attributes", {"swimsuit"}))
#                    if submenu == "swimsuit":
#                        vbox:
#                            style_prefix "appearance_submenu_items"
#                            xfill True
#                            textbutton "Swimsuit":
#                #                xpos 0.10
#                #                action [
#                #                        SetField(shown_npc, "flags.sexyswimsuit", False),
#                #                        SetField(shown_npc, "flags.sluttyswimsuit", False),
#                #                        SetScreenVariable("shown_attributes", {"casual_swimsuit"})
#                #                        ]
#                #                selected not(shown_npc.flags.sexyswimsuit or shown_npc.flags.sluttyswimsuit)
#                #                hovered [
#                #                        SetScreenVariable("shown_attributes", {"casual_swimsuit"})
#                #                        ]
#                            if shown_npc.flags.giftsexy_swimsuit:
#                #                textbutton "Sexy swimsuit":
#                #                    xpos 0.10
#                #                    action [
#                #                            SetField(shown_npc, "flags.sexyswimsuit", True),
#                #                            SetField(shown_npc, "flags.sluttyswimsuit", False),
#                #                            SetScreenVariable("shown_attributes", {"swimsuit"})
#                #                            ]
#                #                    selected shown_npc.flags.sexyswimsuit
#                #                    hovered [
#                #                            SetScreenVariable("shown_attributes", {"sexyswimsuit"})
#                #                            ]
#                            if shown_npc.flags.giftslutty_swimsuit:
#                #                textbutton "Slutty swimsuit":
#                #                    xpos 0.10
#                #                    action [
#                #                            SetField(shown_npc, "flags.sexyswimsuit", False),
#                #                            SetField(shown_npc, "flags.sluttyswimsuit", True),
#                #                            SetScreenVariable("shown_attributes", {"swimsuit"})
#                #                            ]
#                #                    hovered [
#                #                            SetScreenVariable("shown_attributes", {"sluttyswimsuit"})
#                #                            ]
#                #                    selected shown_npc.flags.sluttyswimsuit
