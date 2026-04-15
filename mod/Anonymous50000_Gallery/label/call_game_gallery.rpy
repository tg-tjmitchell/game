label gallery_anonymous50000_game_gallery:
    # call gallery_anonymous50000_setup_game
    # call gallery_anonymous50000_setup_hero    $ CHEAT = True
    call screen main_gallery # call screen cg_gallery    $ CHEAT = False
    call screen gallery_anonymous50000_main
    return

label appearance_clo_mod(tgt):
# ToDo Remove an item from the clothing list, make sure the target doesn't walk around naked, bye bye decency, yay!
# Next Let's create a new list with only the clothes that fit the target, nya ;)
    $ renpy.hide(tgt.id)
    call screen appearance_mod_screen_another_outfit(tgt) onlayer screens
    return

screen appearance_mod_screen_another_outfit(npc=None):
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
        xalign 0.88 # 0.75
        ypos 64 # 100
        # spacing 10
        xsize 696 # 315
        frame:
            ysize 645 # 435
            xsize 696 # 315
            background Frame("gui/inv/inventory_box.png")
            label "[npc.name]" xalign 0.5
            vpgrid id "inventory_vp":
                style_prefix "appearance_items"
                # xfill True
                xpos 10
                ypos 56 # 95
                xsize 696 # 315
                ysize 535 # 352
                cols 4
                # rows 6
                # spacing 5 # 10
                # draggable True
                # mousewheel True
                for dr3ss in OUTFITS:
                    textbutton dr3ss:
                        #xpos 0.10
                        action [
                                #SetField(shown_npc, "flags.sexydate", False),
                                #SetField(shown_npc, "flags.sluttydate", True),
                                SetField(active_girl, "flags.commandOutfit", dr3ss),
                                SetScreenVariable("shown_attributes", {dr3ss})
                                ]
                        hovered [
                                SetScreenVariable("shown_attributes", {dr3ss})
                                ]
                        xsize 150 # 120
                        style "story_type_button" 
                        # selected shown_npc.flags.sluttydate

            vbar value YScrollValue("inventory_vp") left_bar "gui/inv/vertical_idle_bar.png" thumb "gui/inv/vertical_idle_thumb.png" right_bar "gui/inv/vertical_idle_bar.png" xmaximum 11 ymaximum 370 xalign 1.0 ypos 50 unscrollable "hide"

            hbox:
                align (0.5,1.00)
                textbutton "  Reset  " action [SetField(active_girl, "flags.commandOutfit", {}), SetScreenVariable("shown_attributes", {shown_npc.get_clothes()}), Function(hero.cancel_activity), Return()] align (0.0,1.00) style "story_type_button"
                text "                                        "
                textbutton "    Exit    " align (1.00,1.00) xsize 315 action [SetScreenVariable("shown_attributes", {shown_npc.get_clothes()}), Function(hero.cancel_activity), Return()] style "story_type_button"

        if config.developer:
            vbox:
                text "[shown_npc.id] [display_shown]" color "#ff0000"
                text "[submenu]" color "#ff0000"
