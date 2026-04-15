init -15:
    # define nickname_lover_boy = ["Lover-boy", "loverboy"]

    transform customzoom:
        zoom 0.16
    default whichBackground = int('18')
    default nCurrentLayout = Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds[int(whichBackground)]
    image 262Bkgrd = DynamicImage("[nCurrentLayout]")
    default persitempbear_attack = False
    default persitempbird_attack = False
    default persitempvalzer = False
    default persitempcharm = 0
    default persitempdifficulty = 0
    default persitempdog_attack = False
    default persitempfitness = 0
    default persitempknowledge = 0
    default persitemplast_mc_female_name = "Bree"
    default persitemplast_mc_male_name = "Mike"
    default persitempmoney = 0
    default persitempmute_characters = False
    default persitempnotifications = True
    default persitemppregnancy_end = True
    default persitemppregnancy_notification = True
    default persitemproom_display = "h"
    default persitempsexperience = 0
    default persitempshark_attack = False
    default persitempstart_plus = False
    default persitempskills = dict()
    default persitemptalk_subjects = []
    # default persitemp_achievements = dict()
    # default persitemp_achievement_progress = dict()
    # import copy remember [] is an array, {} is an object
    # default persitemp_achievements = copy.deepcopy(persistent._achievements)
    # default persitemp_achievement_progress = copy.deepcopy(persistent._achievement_progress)

#Background Chooser
screen gallery_anonymous50000_background_chooser():
    tag menu

    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_test")] tooltip ""

    $ renpy.scene()
    $ renpy.show("black") # 32 bg/black.webp 33 bg/blank.webp
    $ import re

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        xalign 0.1
        has vpgrid id "gallery_anonymous50000_bg_chooser"
        xmaximum 1100
        ysize config.screen_height - 40
        cols 5
        spacing 5
        transpose False
        draggable True
        mousewheel True

        $ x = 0
        for loop in range(len(Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds)):
            $ matches = re.findall(r"black|blank|_fg_|housemap|_lexi_|map|_night|splash|taxi_car|taxi_shadow|tutorial", str(Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds[x]))
            if not matches:
                imagebutton:
                    idle Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds[x] # image address
                    action [SetVariable("whichBackground", loop), ShowMenu("gallery_anonymous50000_test")]
                    at customzoom
            $ x = x+1
                    # if(x<len(Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds)):
                    #    imagebutton idle im.FactorScale(Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds[x], 0.5) action [SetVariable("Anonymous50000_var.gallery_anonymous50000_background", Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds[x]), Function(saveBackgroundSelection, Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds[x]), ShowMenu("gallery_anonymous50000_main"), Function(Anonymous50000_file_facade.saveJSON)]

    vbar:
        value YScrollValue("gallery_anonymous50000_bg_chooser")
        left_bar "gui/inv/vertical_idle_bar.png"
        right_bar "gui/inv/vertical_idle_bar.png"
        thumb "gui/inv/vertical_idle_thumb.png"
        thumb_offset 63
        left_gutter 63
        right_gutter 63
        maximum 11,359
        xpos 1100
        yalign 0.5


screen main_gallery():
    variant "modded_screen"
    key ["K_ESCAPE", "mouseup_3", "pad_b_press"] action [Hide("main_gallery"), Return()]
    zorder 50 tag menu


    add "gui/main/bg.png"
    frame:
        background Frame("gui/textbox.png", Borders(20, 20, 20, 20))
        has hbox
        xsize 1280
        spacing 15
        viewport id "gallery_person":
            xsize 280
            draggable True
            mousewheel True
            scrollbars "vertical"
            has vbox spacing 1
            for person in sorted(sorted_images):
                $ person_display = " ".join(person.capitalize().split("_"))
                textbutton person_display text_xalign 0.0 text_xoffset 15 style "gallery_button" action [SensitiveIf(GALLERY_ID != person), SetVariable("GALLERY_ID", person)]
            null height 2

        $ grid_content = len(sorted_images[GALLERY_ID]) + 1
        $ _m1_class_gallery__GalleryButton.check_unlock = lambda *args, **kwargs: True
        $ grid_columns = 4
        $ grid_rows = ceil(grid_content / grid_columns)
        $ empty_boxes = (grid_columns * grid_rows) - len(sorted_images[GALLERY_ID])
        vpgrid id "gallery_content":
            cols grid_columns
            spacing 15
            xspacing 32
            draggable True
            mousewheel True
            yfill True
            xfill True
            xsize 1000
            child_size (210, 215)
            scrollbars "vertical"
            for img_name, (_, img_button) in sorted_images[GALLERY_ID].items():
                $ button_displayable = Transform(Transform(img_button, size=(180, 101), fit="cover"), crop=(0, 0, 180, 101))
                hbox:
                    yfill True
                    vbox:
                        xsize 210
                        ysize 215
                        add ls_gallery.make_button(img_name, button_displayable, d=False, xalign=0.5, yalign=0.5)
                        text img_name.capitalize() style "gallery_button_text"
            textbutton "Return" yalign 0.25 action [Hide("main_gallery"), Return()] style "gallery_button"
