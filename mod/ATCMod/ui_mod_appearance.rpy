label appearance_mod(tgt):
    # thedog "WAF WAF, WAF WAF WAF!!!"
    $ renpy.hide(tgt.id)
    call screen appearance_mod_screen(tgt) onlayer screens
    return

screen appearance_mod_screen(npc=None):
    variant "modded_screen"
    style_prefix "appearance"
    key ["K_ESCAPE", "mouseup_3", "pad_b_press"] action Return()
    on "show" action [Hide("smartphone"), Hide("story_tracker"), Function(hide_people)]
    on "hide" action Function(show_people)
    default submenu = None
    default submenu1 = None ####
    default shown_npc = npc
    default shown_attributes = set()
    default refresh = False
    $ pierced_piercings = [v for _, v in shown_npc.piercings.items() if v.pierced]
    frame:
        if not shown_attributes:
            $ shown_attributes = {shown_npc.get_clothes()}
        $ shown_attributes.update({pi.location for pi in pierced_piercings if pi.worn})
        background None
        $ display_shown = " ".join(shown_attributes)
        add "[shown_npc.id] ['anim' if npc.id in anim_tag and persistent.live2d_on else ''] [display_shown]" xalign 0.25
    vbox:
        xalign 0.75
        ypos 100
        spacing 10
        xsize 315
        frame:
            ysize 435
            background "gui/inv/inventory_box.png"
            label "[npc.name]"
            viewport id "inventory_vp":
                style_prefix "appearance_items"
                xfill True
                xpos 10
                ypos 55
                ysize 352
                draggable True
                mousewheel True
                has vbox

                if exp_mod_menu == True:
                    vbox:
                        xfill True
                        textbutton "Outfit":
                            action [
                                    ToggleScreenVariable("submenu", "date", None),
                                    Call("appearance_clo_mod", tgt),
                                    SetScreenVariable("shown_attributes", {"date"})
                                    ]
                            hovered If(not submenu, SetScreenVariable("shown_attributes", {"date"}))

                    vbox:
                        xfill True
                        textbutton "Pregnant":
                            action [
                                    ToggleScreenVariable("submenu", "pregnant", None)
                                    ]
                    if submenu == "pregnant":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            textbutton "Pregnant":
                                xpos 0.10
                                action [
                                        Function(cheat_pregnancy, shown_npc, True),
                                        SetScreenVariable("shown_attributes", {})
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"pregnant"})
                                        ]
                                selected shown_npc.pregnant
                            textbutton "Abortion":
                                xpos 0.10
                                action [
                                        Function(cheat_pregnancy, shown_npc, False),
                                        SetScreenVariable("shown_attributes", {})
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"-pregnant"})
                                        ]
                                selected not shown_npc.pregnant
########################                if shown_npc.flags.giftslave_collar:

                    vbox:
                        xfill True
                        textbutton "Collar":
                            action [
                                    ToggleScreenVariable("submenu", "collar", None)
                                    ]
                    if submenu == "collar":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            textbutton "Wear your collar":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.collared", True),
                                        SetScreenVariable("shown_attributes", {})
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"collar"})
                                        ]
                                selected shown_npc.flags.collared
                            textbutton "Remove your collar":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.collared", False),
                                        SetScreenVariable("shown_attributes", {})
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"-collar"})
                                        ]
                                selected not shown_npc.flags.collared

                if pierced_piercings:
                    vbox:
                        xfill True
                        textbutton "Piercings":
                            action [
                                    ToggleScreenVariable("submenu", "piercings", None),
                                    SetScreenVariable("shown_attributes", {"naked"})
                                    ]
                            hovered If(not submenu, SetScreenVariable("shown_attributes", {"naked"}.union({pi.location for pi in pierced_piercings if pi.worn})))
                    if submenu == "piercings":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            for piercing in pierced_piercings:
                                textbutton "[piercing.location!cl]":
                                    selected piercing.worn
                                    xpos 0.10
                                    action [
                                            ToggleField(shown_npc.piercings, f"{piercing.location}.worn", True, False),
                                            ToggleSetMembership(shown_attributes, piercing.location)
                                            ]

                if shown_npc.is_female:
                    vbox:
                        xfill True
                        textbutton "Pubes":
                            action [
                                    ToggleScreenVariable("submenu", "pubes", None),
                                    SetScreenVariable("shown_attributes", {"naked"})
                                    ]
                            hovered If(not submenu, SetScreenVariable("shown_attributes", {"naked", "pubes" if shown_npc.flags.pubes else ""}))
                    if submenu == "pubes":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            textbutton "Shave your pussy":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.pubes", False),
                                        SetScreenVariable("shown_attributes", {"naked"})
                                        #shown_npc.sub >= 75
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"naked", "-pubes"})
                                        ]
                                selected not shown_npc.flags.pubes
                            textbutton "Stop shaving":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.pubes", True),
                                        SetScreenVariable("shown_attributes", {"naked"})
                                        #shown_npc.sub >= 75
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"naked", "pubes"})
                                        ]
                                selected shown_npc.flags.pubes

                if shown_npc.id in ["hanna"] and shown_npc.is_female:
                    vbox:
                        xfill True
                        textbutton "Armpits":
                            action [
                                    ToggleScreenVariable("submenu", "armpits", None),
                                    SetScreenVariable("shown_attributes", {"naked"})
                                    ]
                    if submenu == "armpits":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            textbutton "Shave your armpits":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.armpits", False),
                                        SetScreenVariable("shown_attributes", {})
                                        #shown_npc.sub >= 50
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"-armpits"})
                                        ]
                                selected not shown_npc.flags.armpits
                            textbutton "Stop shaving":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.armpits", True),
                                        SetScreenVariable("shown_attributes", {})
                                    #shown_npc.sub >= 50
                                        ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"armpits"})
                                        ]
                                selected shown_npc.flags.armpits


                if shown_npc.id in ["aletta", "camila", "kleio", "minami", "sasha", "reona", "cherie", "claire", "kiara"]:
                #and shown_npc.sub >= 25 and not shown_npc.flags.haircutDelay
                    if shown_npc.id == "aletta":
                    # and ("aletta_event_03b" in DONE or "aletta_event_05b" in DONE) and shown_npc.sub >= 50:
                        $ text_do = "Untie your hair"
                        $ text_undo = "Tie your hair"
                    elif shown_npc.id == "camila":
                        $ text_do = "Tie your hair"
                        $ text_undo = "Untie your hair"
                    elif shown_npc.id == "kleio":
                    #and "kleio_twintails_02" in DONE and shown_npc.sub >= 35:
                        $ text_do = "Grow your hair"
                        $ text_undo = "Cut your hair"
                    elif shown_npc.id == "minami":
                    # and "minami_likes_blondes" in DONE:
                        $ text_do = "Dye your hair"
                        $ text_undo = "Undye your hair"
                    elif shown_npc.id == "sasha":
                    # and "sasha_likes_blondes_2" in DONE:
                        $ text_do = "Dye your hair"
                        $ text_undo = "Undye your hair"
                    elif shown_npc.id == "reona" and shown_npc.purity >= 50:
                        $ text_do = "Undye your hair"
                        $ text_undo = "Dye your hair"
                    elif shown_npc.id == "cherie":
                        $ text_do = "Tie your hair"
                        $ text_undo = "Untie your hair"
                    elif shown_npc.id == "claire":
                        $ text_do = "Untie your hair"
                        $ text_undo = "Tie your hair"
                    elif shown_npc.id == "kiara":
                        $ text_do = "Tie your hair"
                        $ text_undo = "Untie your hair"
                    else:
                        $ text_do = None
                        $ text_undo = None

                    if text_do:
                        vbox:
                            xfill True
                            textbutton "Haircut":
                                action [
                                        ToggleScreenVariable("submenu", "haircut", None)
                                        ]
                            if submenu == "haircut":
                                vbox:
                                    style_prefix "appearance_submenu_items"
                                    xfill True
                                    textbutton text_do:
                                        xpos 0.10
                                        action [
                                                SetField(shown_npc, "flags.haircut", True),
                                                SetScreenVariable("shown_attributes", {})
                                                ]
                                        hovered [
                                                SetScreenVariable("shown_attributes", {"haircut"})
                                                ]
                                        selected shown_npc.flags.haircut
                                    textbutton text_undo:
                                        xpos 0.10
                                        action [
                                                SetField(shown_npc, "flags.haircut", False),
                                                SetScreenVariable("shown_attributes", {})
                                                ]
                                        hovered [
                                                SetScreenVariable("shown_attributes", {"nohaircut"})
                                                ]
                                        selected not shown_npc.flags.haircut

                if shown_npc.id in ["morgan"]:
                    vbox:
                        xfill True
                        textbutton "Makeup":
                            action [
                                    ToggleScreenVariable("submenu", "makeup", None),
                                    ]

                    if submenu == "makeup":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            textbutton "Wear makeup":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.nomakeup", False),
                                        SetScreenVariable("shown_attributes", {})
                                        ]# shown_npc.male < 40:
                                hovered [
                                        SetScreenVariable("shown_attributes", {"makeup"})
                                        ]
                                selected not shown_npc.flags.nomakeup
                            textbutton "Remove makeup":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.nomakeup", True),
                                        SetScreenVariable("shown_attributes", {})
                                        ]# shown_npc.male < 40:
                                hovered [
                                        SetScreenVariable("shown_attributes", {"-makeup"})
                                        ]
                                selected shown_npc.flags.nomakeup


                if shown_npc.id in ["bree", "lexi", "minami", "samantha", "sasha"]:
                    vbox:# and shown_npc.sub >= 90:
                        xfill True
                        label "At home:"
                        textbutton "Clothes policy":
                            action [
                                    ToggleScreenVariable("submenu", "home_policy", None),
                                    SetScreenVariable("shown_attributes", {"casual"}),
                                    ]
                            hovered [
                                    If(not submenu, SetScreenVariable("shown_attributes", {"casual", "topless" if shown_npc.flags.topless else "", "naked" if shown_npc.flags.naked else ""})),
                                    ]
                    if submenu == "home_policy":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            textbutton "Clothed":
                                xpos 0.10
                                action [
                                            SetField(shown_npc, "flags.topless", False),
                                            SetField(shown_npc, "flags.naked", False),
                                            SetScreenVariable("shown_attributes", {"casual"})
                                            ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"casual", "-topless", "-naked"})
                                        ]
                                selected not (shown_npc.flags.topless or shown_npc.flags.naked)
                            textbutton "Topless":
                                xpos 0.10
                                action [
                                            SetField(shown_npc, "flags.topless", True),
                                            SetField(shown_npc, "flags.naked", False),
                                            SetScreenVariable("shown_attributes", {"casual", "topless"})
                                            ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"casual", "topless"})
                                        ]
                                selected shown_npc.flags.topless
                            textbutton "Naked":
                                xpos 0.10
                                action [
                                            SetField(shown_npc, "flags.topless", False),
                                            SetField(shown_npc, "flags.naked", True),
                                            SetScreenVariable("shown_attributes", {"casual", "naked"})
                                            ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"casual", "naked"})
                                        ]
                                selected shown_npc.flags.naked



                if shown_npc.id == "cassidy" and shown_npc.status in ["pet", "sex slave"]:
                    vbox:
                        xfill True
                        label "At work:"
                    vbox:
                        xfill True
                        textbutton "Uniform policy":
                            action [
                                    ToggleScreenVariable("submenu", "work_policy", None),
                                    SetScreenVariable("shown_attributes", {"work"}),
                                    ]
                            hovered [
                                    If(not submenu, SetScreenVariable("shown_attributes", {"work"})),
                                    ]
                    if submenu == "work_policy":
                        vbox:
                            xfill True
                            style_prefix "appearance_submenu_items"
                            textbutton "Fully clothed":
                                xpos 0.10
                                action [
                                            SetField(shown_npc, "flags.topless", False),
                                            SetScreenVariable("shown_attributes", {"work"})
                                            ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"work", "-topless"})
                                        ]
                                selected not (shown_npc.flags.topless or shown_npc.flags.naked)
                            textbutton "Topless":
                                xpos 0.10
                                action [
                                            SetField(shown_npc, "flags.topless", True),
                                            SetScreenVariable("shown_attributes", {"work", "topless"})
                                            ]
                                hovered [
                                        SetScreenVariable("shown_attributes", {"work", "topless"})
                                        ]
                                selected shown_npc.flags.topless

                if shown_npc.id in ["aletta", "audrey", "lavish", "shiori"] and game.flags.isceo:
                    vbox:                    #and shown_npc.sub >= 50:
                        xfill True
                        label "At work:"

                    if shown_npc.sub >= 0: # if shown_npc.sub >= 90:
                        vbox:
                            xfill True
                            textbutton "Uniform policy":
                                action [
                                        ToggleScreenVariable("submenu", "work_policy", None),
                                        SetScreenVariable("shown_attributes", {"work"}),
                                        ]
                                hovered [
                                        If(not submenu, SetScreenVariable("shown_attributes", {"work", "topless" if shown_npc.flags.topless else ""})),
                                        ]
                        if submenu == "work_policy":
                            vbox:
                                xfill True
                                style_prefix "appearance_submenu_items"
                                textbutton "Fully clothed":
                                    xpos 0.10
                                    action [
                                                SetField(shown_npc, "flags.topless", False),
                                                SetScreenVariable("shown_attributes", {"work"}),
                                                ]
                                    hovered [
                                            SetScreenVariable("shown_attributes", {"work", "-topless"})
                                            ]
                                    selected not shown_npc.flags.topless
                                textbutton "Topless":
                                    xpos 0.10
                                    action [
                                                SetField(shown_npc, "flags.topless", True),
                                                SetScreenVariable("shown_attributes", {"work", "topless"})
                                                ]
                                    hovered [
                                            SetScreenVariable("shown_attributes", {"work", "topless"})
                                            ]
                                    selected shown_npc.flags.topless

                    vbox:
                        xfill True
                        textbutton "Work uniform":
                            action [
                                    ToggleScreenVariable("submenu", "work", None),
                                    SetScreenVariable("shown_attributes", {"work"}),
                                    ]
                            hovered [
                                    If(not submenu, SetScreenVariable("shown_attributes", {"work", "topless" if shown_npc.flags.topless else ""})),
                                    ]
                    if submenu == "work":
                        vbox:
                            style_prefix "appearance_submenu_items"
                            xfill True
                            textbutton "Casual uniform":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.sexywork", False),
                                        SetScreenVariable("shown_attributes", {"work", "topless" if shown_npc.flags.topless else ""}),
                                        ]
                                selected not shown_npc.flags.sexywork
                                hovered [
                                        SetScreenVariable("shown_attributes", {"work", "topless" if shown_npc.flags.topless else ""}),
                                        ]
                            textbutton "Sexy uniform":
                                xpos 0.10
                                action [
                                        SetField(shown_npc, "flags.sexywork", True),
                                        SetScreenVariable("shown_attributes", {"sexywork", "topless" if shown_npc.flags.topless else ""}),
                                        ]
                                selected shown_npc.flags.sexywork
                                hovered [
                                        SetScreenVariable("shown_attributes", {"sexywork", "topless" if shown_npc.flags.topless else ""}),
                                        ]

            vbar value YScrollValue("inventory_vp") left_bar "gui/inv/vertical_idle_bar.png" thumb "gui/inv/vertical_idle_thumb.png" right_bar "gui/inv/vertical_idle_bar.png" xmaximum 11 ymaximum 370 xalign 1.0 ypos 50 unscrollable "hide"

        fixed:
            xsize 315
            ysize 29
            imagebutton auto "gui/button_%s.png" action [SetScreenVariable("shown_attributes", {shown_npc.get_clothes()}), Function(hero.cancel_activity), Return()]
            text "Exit" color "#ffffff" font "palanquin_bold" xalign 0.5

        if config.developer:
            vbox:
                text "[shown_npc.id] [display_shown]" color "#ff0000"
                text "[submenu]" color "#ff0000"
