init python:
    config.variants.insert(0, "modded_screen")

# original labels_ui
screen npc_info(girl, clear=False):
# screen girl_info(girl, clear=False):
    variant "modded_screen"
    vbox:
        if persistent.new_ui:
            at npc_info
        else:
            at npc_info_old_ui        # oldui at girl_info
        xsize 313 # Add space 4 button oldui xsize 433
        ypos 150 # old_ui 130
        spacing 5
        frame:
            $ text_displayed = 0
            $ info_self_voicing = ""
            background "gui/npc_info_bg.png" # "gui/girl_info_bg.png"
            xpos 100 # Add space 4 button newui fix
            xysize (313, 215) # ysize 235 newui
            add f"gui/id_chibi/{girl.id}.png" ypos 10 xpos 15
            vbox:
                xsize 313
                hbox:
                    ypos 5
                    xalign 1.0
                    xysize (200, 120)
                    yfill True
                    xfill True
                    vbox:
                        if clear:
                            $ text_color = "#FFFFFF"
                        else:
                            $ text_color = gui.text_color
                        spacing 2
                        xfill True
                        text "{b}Name:{/b} [girl.name]" size 15 color text_color font "exo2_regular" alt ""
                        $ info_self_voicing += f"{girl.name}. "
                        $ text_displayed += 1
                        if girl.status:
                            text "{b}Status:{/b} [girl.status!c]" size 15 color text_color font "exo2_regular" alt ""
                            $ info_self_voicing += f"Status: {girl.status}. "
                            $ text_displayed += 1
                        text "{b}Age:{/b} [girl.age + girl.flags.age_increase]" size 15 color text_color font "exo2_regular" alt ""
                        $ info_self_voicing += f"Age: {girl.age + girl.flags.age_increase}. "
                        $ text_displayed += 1
                        if girl.flags.birthdayknown:
                            text f"{{b}}Birthday:{{/b}} {girl.birthday[0].capitalize()}  {girl.birthday[1]}" size 15 color text_color font "exo2_regular" alt ""
                            $ info_self_voicing += f"Birthday: {girl.birthday[0]} {girl.birthday[1]}. "
                            $ text_displayed += 1
                        if girl.is_female:
                            if (girl.sub >= 75 or girl.love >= 150) and girl.sexperience > 1:
                                if girl.flags.pill:
                                    text "{b}Birth control:{/b} Yes" size 15 color text_color font "exo2_regular" alt ""
                                    $ info_self_voicing += "Birth control: Yes. "
                                else:
                                    text "{b}Birth control:{/b} No" size 15 color text_color font "exo2_regular" alt ""
                                    $ info_self_voicing += "Birth control: No. "
                                $ text_displayed += 1
                            if hero.has_skill("fertility_assessment"):
                                if girl.traits is not None:
                                    if girl.is_visibly_pregnant or girl.flags.toldpreg:
                                        text "{b}Fertility:{/b} Pregnant" size 15 color text_color font "exo2_regular" alt ""
                                        $ info_self_voicing += f"Fertility: Pregnant. "
                                    else:
                                        text "{b}Fertility:{/b} [girl.fertility]%" size 15 color text_color font "exo2_regular" alt ""
                                        $ info_self_voicing += f"Fertility: {girl.fertility}%. "
                                $ text_displayed += 1
                        if girl.sexperience >= 1:
                            text "{b}Sex count:{/b} [girl.sexperience]" color text_color size 15 font "exo2_regular" alt ""
                            $ info_self_voicing += f"Sex count: {girl.sexperience}. "
                            $ text_displayed += 1

                        if girl.flags.mikeBabies or girl.flags.otherBabies:
                            $ babies = girl.flags.mikeBabies + girl.flags.otherBabies
                            text "{b}Babies:{/b} [babies]" color text_color size 15 font "exo2_regular" alt ""
                            $ info_self_voicing += f"Babies: {babies}. "
                            $ text_displayed += 1
                        $ job = girl.flags.job
                        if job:
                            text "{b}Job:{/b} " + JOBS[job].name size 15 color text_color font "exo2_regular" alt ""
                            $ info_self_voicing += f"Job: {JOBS[job].name}. "
                            $ text_displayed += 1
                if girl.traits is not None:
                    if girl.traits.known:
                        vbox:
                            if text_displayed >= 7:
                                ypos 11 + 20 * (text_displayed - 7)
                            xpos 10
                            xsize 303
                            xfill True
                            python:
                                traits = ""
                                line_limit = 39
                                entries = remains = 0
                                for trait in girl.traits.known:
                                    trait = trait.replace("_", " ").capitalize() + ", "
                                    if (len(traits) - entries) + len(trait) > (line_limit * (entries + 1)) - remains:
                                        traits += "\n"
                                        entries += 1
                                        remains += (line_limit * entries) - (len(traits) - entries)
                                    traits += trait
                                   # print (trait)
                                traits = traits[:-2]
                            text "{b}Traits{/b}" size 15 color text_color font "exo2_regular" alt ""
                            text traits size 15 color text_color font "exo2_regular" alt ""
                            $ info_self_voicing += f"Traits: {traits}, "
           # button:
           #     style "empty"
           #     action NullAction()
           #     keyboard_focus False
           #     alt info_self_voicing

        for attr in girl.get_attributes():
        # Mod Code for Girl Info not show if menu visible
            if attr.visible() and exp_mod_menu == False and experimental_cheat == True:
                $ attr_bar_ui = attr.for_ui()
                hbox spacing 5 xpos 40: # newui add xpos
                    textbutton "<<" action [Function(cheat_attribute, attr, -50)] sensitive not attr.is_min style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                    textbutton "<" action [Function(cheat_attribute, attr, -5)] sensitive not attr.is_min style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                    fixed:
                        xsize 313
                        ysize 31
                        bar:
                            value attr_bar_ui['vbar']['value']
                            range attr_bar_ui['vbar']['range']
                            left_bar "gui/bar_full_big.png"
                            right_bar "gui/bar_empty_big.png"
                        bar:
                            value attr_bar_ui['lbar']['value']
                            range attr_bar_ui['lbar']['range']
                            left_bar "gui/bar_" + attr_bar_ui['lbar']['left'] + "_big.png"
                            right_bar "gui/bar_" + attr_bar_ui['lbar']['right'] + "_big.png"
                        add attr_bar_ui['icon'] align (0.25, 0.5)
                        text str(attr) align (0.5, 0.5) size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
                        if attr_bar_ui['lock']:
                            add "gui/icons/icon_lock.png" align (0.87, 0.5)
                    textbutton ">" action [Function(cheat_attribute, attr, 5)] sensitive not attr.is_max align (1.175, 0.5) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                    textbutton ">>" action [Function(cheat_attribute, attr, 100)] sensitive not attr.is_max align (1.35, 0.5) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
#            elif game.active_date.on_date(girl.id):
#                # old ui hbox spacing 5 yalign 0.0 xalign 0.5:
#                hbox spacing 5 xpos 100:#newui
#                    $ score = game.active_date.score
#                    $ if score > 100: score = 100
#                    $ if score < 0: score = 0
#                    fixed:
#                        xsize 313
#                        ysize 31
#                        bar value score range 100 left_bar "gui/bar_full_big.png" right_bar "gui/bar_empty_big.png"
#                        hbox spacing 10 xalign 0.5:
#                            add "gui/icons/icon_dating.png" yalign 1.0
#                            text str(score) + "%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            elif attr.visible(): # original code
                $ attr_bar_ui = attr.for_ui()
                hbox spacing 5 xpos 100: # newui keep alligned
                    fixed:
                        xysize (313, 31)
                        bar:
                            value attr_bar_ui['vbar']['value']
                            range attr_bar_ui['vbar']['range']
                            left_bar "gui/bar_full_big.png"
                            right_bar "gui/bar_empty_big.png"
                        bar:
                            value attr_bar_ui['lbar']['value']
                            range attr_bar_ui['lbar']['range']
                            left_bar f"gui/bar_{attr_bar_ui['lbar']['left']}_big.png"
                            right_bar f"gui/bar_{attr_bar_ui['lbar']['right']}_big.png"
                        add attr_bar_ui['icon'] align (0.25, 0.5)
                        text attr_bar_ui['text'] align (0.5, 0.5) size 23 color "#ffffff" font "exo2_regular" alt ""
                        if attr_bar_ui['lock']:
                            add "gui/icons/icon_lock.png" align (0.87, 0.5)
                        button:
                            style "empty"
                            action NullAction()
                            keyboard_focus False
                            alt replace_tags_alt(f"{attr_bar_ui['icon']} {attr_bar_ui['text']} {' is Lock' if attr_bar_ui['lock'] else ''}")

        if game.active_date.on_date(girl.id):
            hbox spacing 5 yalign 0.0 xalign 0.5: # added xalign
                $ score = game.active_date.score
                if score > 100:
                    $ score = 100
                if score < -100:
                    $ score = -100
                fixed:
                    xysize (313, 31)
                    bar value score range 100 left_bar "gui/bar_full_big.png" right_bar "gui/bar_empty_big.png"
                    hbox spacing 10 xalign 0.5:
                        add "gui/icons/icon_dating.png" yalign 1.0
                        text str(score) + "%" yalign 0.5 size 23 color "#ffffff" font "exo2_regular" alt ""

    # Mod Code for Girl Info
    if experimental_cheat==True:
        hbox:
            xsize 313
            ysize 31
            if persistent.new_ui:
                pos (165, 64) # 110) # 125,110)
                # xsize 375
            else:
                pos (135, 64) # 96, 64)
                # xsize 413
            spacing 5
            textbutton "Menu" action ToggleVariable("exp_mod_menu") text_xalign 0.5 text_yalign 0.63 style "cheats_button" ysize 31
            #button  place holder for more function
            ## textbutton "whatever" ...


    # adition code for menu
    if exp_mod_menu == True:
        frame style "cheats_frame":
            xsize 313
            if persistent.new_ui:
                pos (165, 90) # 135)
                # xsize 375
                # ysize 30
            else:
                pos (135,90) # 35 96
                # xsize 433
                # ysize 2650
            has vbox xalign 0.5
            $ tgt = Person.find(girl)
            if girl.traits is not None:
                textbutton "Learn All Traits" action [Function(cheat_traits, tgt)] sensitive cheat_has_traits(tgt) style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "aletta":
                textbutton "Fertility Override: [fer_over_aletta]" action [ToggleVariable("fer_over_aletta")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_aletta == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_aletta", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_aletta] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "alexis":
                textbutton "Fertility Override: [fer_over_alexis]" action [ToggleVariable("fer_over_alexis")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_alexis == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_alexis", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_alexis] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "amy":
                textbutton "Fertility Override: [fer_over_amy]" action [ToggleVariable("fer_over_amy")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_amy == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_amy", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_amy] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "angela":
                textbutton "Fertility Override: [fer_over_angela]" action [ToggleVariable("fer_over_angela")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_angela == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_angela", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_angela] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "anna":
                textbutton "Fertility Override: [fer_over_anna]" action [ToggleVariable("fer_over_anna")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_anna == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_anna", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_anna] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "audrey":
                textbutton "Fertility Override: [fer_over_audrey]" action [ToggleVariable("fer_over_audrey")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_audrey == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_audrey", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_audrey] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "ayesha":
                textbutton "Fertility Override: [fer_over_ayesha]" action [ToggleVariable("fer_over_ayesha")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_ayesha == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_ayesha", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_ayesha] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "bree":
                textbutton "Fertility Override: [fer_over_bree]" action [ToggleVariable("fer_over_bree")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_bree == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_bree", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_bree] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "camila":
                textbutton "Fertility Override: [fer_over_camila]" action [ToggleVariable("fer_over_camila")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_camila == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_camila", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_camila] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "cassidy":
                textbutton "Fertility Override: [fer_over_cassidy]" action [ToggleVariable("fer_over_cassidy")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_cassidy == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_cassidy", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_cassidy] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "cherie":
                textbutton "Fertility Override: [fer_over_cherie]" action [ToggleVariable("fer_over_cherie")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_cherie == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_cherie", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_cherie] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "emma":
                textbutton "Fertility Override: [fer_over_emma]" action [ToggleVariable("fer_over_emma")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_emma == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_emma", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_emma] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "hanna":
                textbutton "Fertility Override: [fer_over_hanna]" action [ToggleVariable("fer_over_hanna")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_hanna == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_hanna", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_hanna] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "harmony":
                textbutton "Fertility Override: [fer_over_harmony]" action [ToggleVariable("fer_over_harmony")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_harmony == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_harmony", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_harmony] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "kat":
                textbutton "Fertility Override: [fer_over_kat]" action [ToggleVariable("fer_over_kat")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_kat == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_kat", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_kat] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "kleio":
                textbutton "Fertility Override: [fer_over_kleio]" action [ToggleVariable("fer_over_kleio")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_kleio == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_kleio", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_kleio] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "kylie":
                textbutton "Fertility Override: [fer_over_kylie]" action [ToggleVariable("fer_over_kylie")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_kylie == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_kylie", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_kylie] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "lavish":
                textbutton "Fertility Override: [fer_over_lavish]" action [ToggleVariable("fer_over_lavish")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_lavish == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_lavish", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_lavish] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "lexi":
                textbutton "Fertility Override: [fer_over_lexi]" action [ToggleVariable("fer_over_lexi")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_lexi == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_lexi", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_lexi] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "minami":
                textbutton "Fertility Override: [fer_over_minami]" action [ToggleVariable("fer_over_minami")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_minami == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_minami", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_minami] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "morgan":
                textbutton "Fertility Override: [fer_over_morgan]" action [ToggleVariable("fer_over_morgan")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_morgan == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_morgan", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_morgan] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "palla":
                textbutton "Fertility Override: [fer_over_palla]" action [ToggleVariable("fer_over_palla")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_palla == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_palla", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_palla] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "reona":
                textbutton "Fertility Override: [fer_over_reona]" action [ToggleVariable("fer_over_reona")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_reona == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_reona", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_reona] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "samantha":
                textbutton "Fertility Override: [fer_over_samantha]" action [ToggleVariable("fer_over_samantha")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_samantha == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_samantha", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_samantha] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "sasha":
                textbutton "Fertility Override: [fer_over_sasha]" action [ToggleVariable("fer_over_sasha")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_sasha == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_sasha", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_sasha] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "shiori":
                textbutton "Fertility Override: [fer_over_shiori]" action [ToggleVariable("fer_over_shiori")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_shiori == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_shiori", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_shiori] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
            if girl == "claire":
                textbutton "Fertility Override: [fer_over_claire]" action [ToggleVariable("fer_over_shiori")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_shiori == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_claire", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_shiori] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
           #  if girl == "danny":
           #  if girl == "dwayne":
           #  if girl == "dylan":
           #  if girl == "jack":
            if girl == "kiara":
                textbutton "Fertility Override: [fer_over_kiara]" action [ToggleVariable("fer_over_kiara")]  style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
                if fer_over_shiori == True:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            bar:
                                value VariableValue("fmod_shiori", range=100)
                                left_bar "gui/bar_full_big.png"
                                right_bar "gui/bar_empty_big.png"
                            hbox spacing 10 xalign 0.5:
                                text "[fmod_shiori] %" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"               
                else:
                    hbox spacing 5 yalign 0.0 xalign 0.5:
                        fixed:
                            xsize 313
                            ysize 31
                            hbox spacing 10 xalign 0.5:
                                text " " yalign 0.5 size 23
                                text " " yalign 0.5 size 23
                                text f"Fertility: {girl.fertility}%" yalign 0.5 size 23 color "#ffffff" font "gui/fonts/Exo_2/Exo2-Regular.ttf"
           #  if girl == "master":
           #  if girl == "mike":
           #  if girl == "ryan":
           #  if girl == "scottie":
           #  if girl == "shawn":
           #  if girl == "victor":
           #  if girl == "violaine":
            if active_girl.flags.followme:
                    textbutton "{color=#FF0000}Stop following me!!" action [SetField(active_girl, "flags.followme", False)] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            else:
                    textbutton "{color=#00FFFF}Follow me!!" action [SetField(active_girl, "flags.followme", True)] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            textbutton "Fix Name & NickName" action Call("n1ck_g1rl") style "cheats_button" text_xalign 0.5 text_yalign 0.63
            textbutton "Proactively ask for date: [proactively_asking_4_date]" action ToggleVariable("proactively_asking_4_date") style "cheats_button" text_xalign 0.5 text_yalign 0.63 ysize 31
            textbutton "Appearance" action [Call("appearance_mod", tgt)] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            textbutton "Force Ask on a date" action Call("date_her") style "cheats_button" text_xalign 0.5 text_yalign 0.63
            textbutton "Harem Showdown Ready" action [Function(cheat_showdown, tgt)] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            #textbutton "Ask Hot Coffee" action Call("call expression f"date_ask_fuck_date_dialogues_1_{hero.gender}"") style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "aletta" and game.room == "office":
                textbutton "{color=#FF0000}Meet my sexy boss!" action [Call("al3tt4_b0ss")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                textbutton "{color=#FF0000}Aletta sidestory" action [Call("al3tt4_s1d3")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "alexis":
                textbutton "{color=#FF0000}ntr justice!" action [Call("al3xis_s3lf")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "amy" and game.room == "cinema":
                #    textbutton "{color=#FF0000}Meet !" action [Call("I got kicked from the Electronic Store")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
                textbutton "{color=#FF0000}Go to see Feeblejuice" action [Call("am1_k1nk")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "angela" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Yo Momma bj!" action [Call("m0m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "anna" and hero.is_male:
                #    textbutton "{color=#FF0000}Meet !" action [Call("band harem")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "audrey" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("coworker")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "ayesha" and game.room == "gym":
                textbutton "{color=#FF0000}Start taming harem!" action [Call("t4m1ng_h4r3m")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "bree" and game.room == "livingroom" and hero.is_male:
                textbutton "{color=#FF0000}Enable [bree.name] Maid & Gamer!" action [Call("bree_m41dg4m3r")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "camila" and game.room == "cinema":
                textbutton "{color=#FF0000}Meet the sexy inspector!" action [Call("camila_sexy_1nspect0r")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "cassidy" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("daughter of Dwayne")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "cherie" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("Disabled")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "danny" and hero.is_female:
                #    textbutton "{color=#FF0000}Meet !" action [Call("lexi pimp")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "dwayne" and hero.is_female:
                #    textbutton "{color=#FF0000}Meet !" action [Call("hero.flags.office_boss")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "hanna" and game.room == "gim":
                #    textbutton "{color=#FF0000}Meet !" action [Call("Be fit to notice me")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "harmony" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("Harmony became a nun")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
                #    textbutton "{color=#FF0000}Start goodevil harem !" action [Call("g00d3v1l_h4r3m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
                #    textbutton "{color=#FF0000}start purity harem !" action [Call("bvf4nd_h4r3m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63 # purity_harem_event_01 complete harmony first
            # if girl == "jack" and hero.is_female:
                #    textbutton "{color=#FF0000}Meet !" action [Call("FemaleMCfriend")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "kat":
                textbutton "{color=#FF0000}Meet the g4m3r g1rl!" action [Call("k4t_n07hyr4")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "kleio" and game.room == "livingroom":
                textbutton "{color=#FF0000}Meet a member of the band!" action [Call("m0rg4n_kl31o_loml")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "kylie":
                if kylie.flags.arrest:
                    textbutton "{color=#FF0000}Make Kylie an Angel!!" action [ToggleVariable("kylie.flags.arrest"), SetVariable("kylie.flags.killed", ""), SetVariable("kylie.flags.schedule", "default"), SetVariable("kylie.flags.nodate", "False"), SetVariable("kylie.flags.noproposedate", "False")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                else:
                    textbutton "{color=#00FFFF}Attend Kylie's trial!!" action [ToggleVariable("kylie.flags.arrest"), SetVariable("kylie.flags.killed", "sasha"), Call("kylie_trial_2_mod")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                if game.room == "university":
                    textbutton "{color=#FF0000}Meet my end, i m so kinky!" action [Call("kyl13_n0c0ps")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "lavish" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("office pet")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "lexi" and game.room == "livingroom":
                textbutton "{color=#FF0000}Start home harem!" action [Call("h0m3_h4r3m")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                #    textbutton "{color=#FF0000}Start goodevil harem !" action [Call("g00d3v1l_h4r3m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
                #    textbutton "{color=#FF0000}start purity harem !" action [Call("bvf4nd_h4r3m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63 # purity_harem_event_01 complete harmony first
                #    textbutton "{color=#FF0000}Start whore harem !" action [Call("wh0r3_h4r3m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "master" and hero.is_female:
                #    textbutton "{color=#FF0000}Meet !" action [Call("pervy of beach")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "mike" and hero.is_female:
                #    textbutton "{color=#FF0000}Meet !" action [Call("mike_female_event_01")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "minami" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("adopted sister")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "morgan" and game.room == "cinema":
                textbutton "{color=#FF0000}Meet an old friend from school!" action [Call("m0rg4n_kl31o_loml")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "palla" and palla.flags.storepaid:
                #    textbutton "{color=#FF0000}Meet !" action [Call("palla_event_02 dress sex")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "reona" and game.room == "university":
                #    textbutton "{color=#FF0000}Reona help Jack !" action [Call("reona_jack_01")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
                #    textbutton "{color=#FF0000}Start whore harem !" action [Call("wh0r3_h4r3m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
                #    textbutton "{color=#FF0000}start purity harem !" action [Call("bvf4nd_h4r3m")] style "cheats_button" text_xalign 0.5 text_yalign 0.63 # purity_harem_event_01 complete harmony first
            # if girl == "ryan" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("Disabled")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "samantha":
                #    textbutton "{color=#FF0000}Meet !" action [Call("Ryan tr0j4n")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
                textbutton "{color=#FF0000}Meet my dreams girl!" action [Call("emm4_loml")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "emma": # and game.room == "bakery":
                textbutton "{color=#FF0000}Meet my dreams girl!" action [Call("emm4_loml")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                hbox spacing 5: #    def emma_size_limit_calc(size_limit)
                    textbutton "-" action [Function(cheat_eslc, "minus", -5)] style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                    text f"emma_too_small: {emma.sexperience + emma.flags.loose}" #        return (emma.sexperience + emma.flags.loose) < size_limit
                    textbutton "+" action [Function(cheat_eslc, "addme", 5)] align (1.175, 0.5) style "cheats_button" text_xalign 0.5 text_yalign 0.63 text_size 30 xsize 31 ysize 31
                textbutton "{color=#FF0000}Sam GF Emma remover" action [SetVariable("emma.flags.samgirlfriend", "False")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63 # Sam intoduction as GF remover (Between Introduction and Emmas slumberparty)
                textbutton "{color=#FF0000}Date Emma & Bree is Ok" action [SetVariable("emma.flags.lovepoints", "100"), SetVariable("emma.flags.breeok", "True"), SetVariable("emma.flags.unpilled", "False")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63 # Emma Date Testpoints (After Bree and Emma in the school
            else:
                textbutton "Sexperience" action [Function(cheat_sexperience, tgt)] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl == "sasha":
                if game.room == "livingroom":
                    textbutton "{color=#FF0000}Start band harem!" action [Call("b4nd_h4r3m")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                textbutton "{color=#FF0000}Super Power Start!" action [Call("powwahpl0x")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                if sasha.flags.boobjob:
                    textbutton "{color=#00FFFF}Boobjob Gone!!" action [ToggleVariable("sasha.flags.boobjob")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
                else:
                    textbutton "{color=#FF0000}Boobjob Done!!" action [ToggleVariable("sasha.flags.boobjob")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "scottie" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("sasha lunk head")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "shawn" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("Disabled")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "shiori" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("my sexy secretary")] style "cheats_button" text_xalign 0.5 text_yalign 0.63
            # if girl == "victor" and game.room == "livingroom":
                #    textbutton "{color=#FF0000}Meet !" action [Call("Disabled")] style "cheats_button" text_xalign 0.5 text_yalign 0.63

            if girl.flags.cheated: # for the other girl start
                textbutton "{color=#FF0000}I've Cheated " + girl + "!!" action [ToggleVariable("girl.flags.cheated")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            else:
                textbutton "{color=#00FFFF}You're the Only One!!" action [ToggleVariable("girl.flags.cheated")] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            if girl.flags.drinks < 2:
                textbutton "{color=#FF0000}Date Drunk +3!!" action [SetScreenVariable("girl.flags.drinks", 3)] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
            else:
                textbutton "{color=#00FFFF}Sober up!!" action [SetScreenVariable("girl.flags.drinks", 1)] text_style "ui_text_error" style "cheats_button" text_xalign 0.5 text_yalign 0.63
#        "About your outfits":
#            menu:
#                "Wear your old dress" if active_girl.flags.sexydate or active_girl.flags.sluttydate:
#                        $ active_girl.flags.sexydate = False
#                        $ active_girl.flags.sluttydate = False
#                        jump maincheat
#                "Wear your sexy dress" if not active_girl.flags.sexydate and active_girl.flags.giftsexy_dress:
#                    $ active_girl.flags.sluttydate = False
#                    $ active_girl.flags.sexydate = True
#                "Wear your slutty dress" if not active_girl.flags.sluttydate and active_girl.flags.giftslutty_dress:
#                    $ active_girl.flags.sexydate = False
#                    $ active_girl.flags.sluttydate = True
#                "Wear your old swimsuit" if active_girl.flags.sexyswimsuit:
#                    $ active_girl.flags.sexyswimsuit = False
#                "Wear your sexy swimsuit" if not active_girl.flags.sexyswimsuit and active_girl.flags.giftsexy_swimsuit:
#                    $ active_girl.flags.sexyswimsuit = True
#                "Wear your collar" if active_girl.flags.giftslave_collar and not active_girl.flags.collared:
#                    $ active_girl.flags.collared = True
#                    $ active_girl.status = "sex slave"
#                    $ active_girl.flags.mikeNickname = "master"
#                "Remove your collar" if active_girl.flags.giftslave_collar and active_girl.flags.collared:
#                    $ active_girl.flags.collared = False
#                    if active_girl.flags.previous_status:
#                        $ active_girl.status = active_girl.flags.previous_status
#                    else:
#                        $ active_girl.status = "friend"
#                    $ active_girl.flags.mikeNickname = None
#                "Remove your top at work" if active_girl.id == "cassidy" and cassidy.status in ["pet", "sex slave"] and not cassidy.flags.topless:
#                    $ cassidy.flags.topless = True
#                "Put your top back" if active_girl.id == "cassidy" and cassidy.status in ["pet", "sex slave"] and cassidy.flags.topless:
#                    $ cassidy.flags.topless = False
#                "Remove your top at home" if active_girl.id in ["bree", "lexi", "minami", "samantha", "sasha"] and active_girl.sub >= 90 and not active_girl.flags.topless:
#                    $ active_girl.flags.topless = True
#                "Put your top back" if active_girl.id in ["bree", "lexi", "minami", "samantha", "sasha"] and active_girl.flags.topless:
#                    $ active_girl.flags.topless = False
#                "Remove your clothes at home" if active_girl.id in ["bree", "lexi", "minami", "samantha", "sasha"] and active_girl.sub >= 90 and not active_girl.flags.naked:
#                    $ active_girl.flags.naked = True
#                "Put your clothes back" if active_girl.id in ["bree", "lexi", "minami", "samantha", "sasha"] and active_girl.flags.naked:
#                    $ active_girl.flags.naked = False
#                "Cancel":
#                    $ hero.cancel_activity() # for the other girl end
            textbutton "{color=#FF0000}Reset Chr INFO ! I miss You !" action [Function(cheat_imissyou, tgt)] text_style "ui_text_warning" style "cheats_button" text_xalign 0.5 text_yalign 0.63

screen overlay_ui():
    variant "modded_screen"
    default helper = False
    # default uitooltip = ""
    if helper:
        $ helper_name, helper_type = helper # $ helper_position, helper_name, helper_type = helper
    zorder 1
    # if game.room not in ["map", "housemap"]:
    #    timer 4 action clean_notifications repeat True
    use button_screen
    if renpy.variant( [ "touch", "android" ] ):
        vbox xpos 6 ypos 660:
            textbutton "ATCM" action ToggleScreen("clvngsatcm") style "cheats_button" xsize 75 ysize 31 text_xalign 0.5 text_yalign 0.5 text_size 20 text_color "#ffffff" text_hover_color "#828282" text_selected_color "#0099ff" text_selected_hover_color "#0099ff"
            textbutton "Extra" action ToggleScreen("clvngsextra") style "cheats_button" xsize 75 ysize 31 text_xalign 0.5 text_yalign 0.5 text_size 20 text_color "#ffffff" text_hover_color "#828282" text_selected_color "#0099ff" text_selected_hover_color "#0099ff"
            key "z" action ToggleScreen("clvngsatcm")
    else:
        hbox xpos 10 ypos 680 spacing 10:
            textbutton "ATCM" action ToggleScreen("clvngsatcm") style "cheats_button" xsize 75 ysize 31 text_xalign 0.5 text_yalign 0.5 text_size 20 text_color "#ffffff" text_hover_color "#828282" text_selected_color "#0099ff" text_selected_hover_color "#0099ff"
            textbutton "Extra" action ToggleScreen("clvngsextra") style "cheats_button" xsize 75 ysize 31 text_xalign 0.5 text_yalign 0.5 text_size 20 text_color "#ffffff" text_hover_color "#828282" text_selected_color "#0099ff" text_selected_hover_color "#0099ff"
            key "z" action ToggleScreen("clvngsatcm")

    $ quick_menu = True

    default self_voicing_date = f"{game.calendar.hour_of_day}:00\n{game.calendar.day_of_week_name} {game.calendar.day_of_season} {game.calendar.season_name}"
    if not HIDE_UI:

#        if persistent.notifications == True and NOTIFICATIONS and game.room not in ["map", "housemap", ]:
#            vbox xalign 1.0 ypos 120 spacing 5:
#                for n in NOTIFICATIONS[-8:]:
#                    frame:
#                        background "gui/notification_box.png"
#                        xminimum 100
#                        ysize 50
#                        xpadding 10
#                        text n[0] yalign 0.5 style "ui_text"
        #addition code
        if experimental_cheat == True:
            hbox spacing 10:
                xpos 144
                ypos 10
                vbox xsize 218:
                    textbutton " " action ToggleScreen("timeui") style "cheats_button" ysize 45

                if game.room != "map":

                    vbox xsize 297:
                        textbutton " " action ToggleScreen("needui") style "cheats_button" ysize 45

                    vbox xsize 297:
                        textbutton " " action ToggleScreen("attrui") style "cheats_button" ysize 45

                    vbox xsize 150:
                        textbutton " " action [Function(cheat_money, 1000000)] style "cheats_button" ysize 45



        if persistent.notifications == True and NOTIFICATIONS and game.room not in ["map", "housemap", "mallmap"]:
            $ display_notifications()

        hbox xalign 0.5 ypos 10 spacing 10:

            frame:
                xysize (80, 80)
                style "invisible_frame"
                has imagebutton auto "gui/phone/ico_smart_%s.png"
                align (0.5, 0.5)
                if renpy.get_screen(["room", "smartphone", "map", "housemap", "mallmap"]):
                    action ToggleScreen("smartphone")
                else:
                    sensitive False
                alt "smartphone"

            hbox spacing 10:
                python:
                    is_sick = game.flags.sick
                    is_injured = game.flags.injured
                vbox:
                    xsize 218

                    spacing 5
                    box_justify True
                    vbox:
                        spacing 0
                        frame:
                            xfill True
                            ysize 47
                            padding (14, 9)
                            if game.calendar.is_day:
                                background "gui/datebox_day.png"
                            else:
                                background "gui/datebox_night.png"

                            python:
                                hour = f"{game.calendar.hour_of_day}:00"
                                day = game.calendar.day_of_week_short_name.capitalize()
                                date = str(game.calendar.day_of_season)
                                icon = f"gui/icons/icon_{game.calendar.season_name}.png"
                            hbox:
                                align (1.0, 0.5)
                                spacing 5
                                style_prefix "ui"
                                text hour alt ""
                                text day alt ""
                                text date alt ""
                                add icon
                            # button:
                            #     style "empty"
                            #     action NullAction()
                            #     keyboard_focus False
                            #     alt self_voicing_date

                        if game.flags.alarm_clock and game.room == "bedroom1":
                            frame:
                                xfill True
                                ysize 40
                                yoffset -5
                                padding (19, 10)
                                background "gui/alarm_box.png"
                                hbox spacing 10 align (0.5, 0.5):
                                    add "gui/icons/icon_hour.png" yalign 0.5
                                    text "[game.flags.alarm_time]:00" alt "" size 22 color "#006284"
                                # button:
                                #     style "empty"
                                #     action NullAction()
                                #     keyboard_focus False
                                #     alt "Sickness for [game.timers.sick] day"
                    if not renpy.get_screen(["smartphone", "story_tracker", "smartphone_choice", "inventory", "shopping"]):
                        if is_sick:
                            textbutton "[game.timers.sick] ['day' if game.timers.sick == 1 else 'days']":
                                text_style "ui_text"
                                text_xalign 0.5
                                xfill True
                                padding (0, 0)
                                background "gui/physicalstates_icons/physicalstate_sickness.png"
                                sensitive None
                                action NullAction()
                                keyboard_focus False
                                alt "Sickness for [game.timers.sick] day"
                        if is_injured:
                            textbutton "[game.timers.injured] ['day' if game.timers.injured == 1 else 'days']":
                                text_style "ui_text"
                                text_xalign 0.5
                                xfill True
                                padding (0, 0)
                                background "gui/physicalstates_icons/physicalstate_bleed.png"
                                sensitive None
                                action NullAction()
                                keyboard_focus False
                                alt "Injured for [game.timers.injured] day"

                if game.room != "map" or persistent.new_ui:

                    frame xysize (297, 47) style "overlay_ui_frame":
                        has hbox align (0.5, 0.5) spacing 5
                        for need in sorted(hero.get_needs(), key=lambda x: x.name):
                            frame xysize (64, 40):
                                style "empty"
                                yalign 0.5
                                hbox spacing 3:
                                    yalign 0.5
                                    fixed xysize (32, 32):
                                        add need.icon align (0.5, 0.5)
                                    if need < 1:
                                        label str(need) alt "" xsize 30 text_style "ui_text_error"
                                    elif need < 3:
                                        label str(need) alt "" xsize 30 text_style "ui_text_warning"
                                    else:
                                        label str(need) alt "" xsize 30 text_style "ui_text"
                              #  button:
                              #      style "empty"
                              #      action NullAction()
                              #      keyboard_focus False
                              #      alt need.name + str(need)

                    frame xysize (297, 47) style "overlay_ui_frame":
                        has hbox align (0.5, 0.5) spacing 9
                        for attr in sorted(hero.get_attributes(), key=lambda x: x.name):
                            if attr.name != "Morality":
                                frame xysize (77, 40):
                                    style "empty"
                                    yalign 0.5
                                    hbox spacing 7:
                                        yalign 0.5
                                        fixed xysize (32, 32):
                                            add attr.get_icon() align (0.5, 0.5)
                                        label str(attr) alt "" xsize 45 text_style "ui_text"
                                   # button:
                                   #     style "empty"
                                   #     action NullAction()
                                   #     keyboard_focus False
                                   #     alt attr.name + str(attr)

                    fixed xysize (150, 90):

                        frame xysize (150, 47) style "overlay_ui_frame":
                            add hero.money.icon yalign 0.5
                            $ money = str(hero.money)
                            label money alt "" align (1.0, 0.5) text_style "ui_text"
                           # button:
                           #     style "empty"
                           #     action NullAction()
                           #     keyboard_focus False
                           #     alt "money" + money

                        # added some button
                        if (
                        game.active_date or
                        (game.room in ["studio"] and game.flags.bandpractice) or
                        (Room.has_tag(game.room, 'home') and game.flags.chores < 100 and not game.flags.cleaningservices) or
                        (Room.has_tag(game.room, 'work') and (game.flags.worksatisfaction or game.flags.underinvestigation)) or
                        (game.room == 'bedroom1' and game.flags.alarm_clock)
                        ) and IN_EVENT_WITH != "tuto":
                            fixed xysize (218, 31) align (1.0, 1.0):
                                default self_voicing_progressbar = ""
                                if game.active_date:
                                    $ self_voicing_progressbar = "date: " + str(game.active_date.score) + "%"
                                    use percentile(game.active_date.score, "gui/icons/icon_dating.png", lower_bound=-100)
                                    if experimental_cheat == True:
                                        textbutton "Max" action [Function(cheat_date)] style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 62 ysize 31 xalign -1
                                elif game.room in ["studio"] and game.flags.bandpractice:
                                    $ self_voicing_progressbar = "guitar: " + str(game.flags.bandpractice) + "%"
                                    use percentile(game.flags.bandpractice, "gui/icons/icon_guitar.png")
                                    if experimental_cheat == True:
                                        textbutton "+10" action ui.callsinnewcontext("band_cheat") style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 62 ysize 31 xalign -1
                                elif Room.has_tag(game.room, 'home') and game.flags.chores < 100 and not game.flags.cleaningservices:
                                    $ self_voicing_progressbar = "chores: " + str(game.flags.chores) + "%"
                                    use percentile(game.flags.chores, "gui/icons/icon_chores.png")
                                    if experimental_cheat == True:
                                        textbutton "+75" action ui.callsinnewcontext("chores_cheat") style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 62 ysize 31 xalign -1
                                elif Room.has_tag(game.room, 'work') and game.flags.underinvestigation:
                                    $ self_voicing_progressbar = "investigation" + str(game.flags.workinvestigation) + "%"
                                    use percentile(game.flags.workinvestigation, "gui/icons/icon_investigation.png")
                                    if experimental_cheat == True:
                                        textbutton "+10" action ui.callsinnewcontext("investigation_cheat") style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 62 ysize 31 xalign -1
                                elif Room.has_tag(game.room, 'hospital') and game.flags.angelainvestigation and not game.flags.angela_test_results:
                                    $ self_voicing_progressbar = "investigation" + str(game.flags.angelainvestigation) + "%"
                                    use percentile(game.flags.angelainvestigation, "gui/icons/icon_investigation.png")
                                    if experimental_cheat == True:
                                        textbutton "+10" action ui.callsinnewcontext("investigation_cheat") style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 62 ysize 31 xalign -1
                                elif Room.has_tag(game.room, 'work') and game.flags.worksatisfaction and not game.flags.capped_promotion:
                                    $ val = game.flags.worksatisfaction * 2 if not game.flags.promoted else game.flags.worksatisfaction
                                    $ self_voicing_progressbar = "career: " + str(val) + "%"
                                    use percentile(val, "gui/icons/icon_career.png")
                                    if experimental_cheat == True:
                                        textbutton "+50" action ui.callsinnewcontext("work_cheat") style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 62 ysize 31 xalign -1
                                elif Room.has_tag(game.room, 'work') and game.flags.capped_promotion:
                                    bar value StaticValue(100/100.) style "overlay_ui_bar"
                                    hbox spacing 10 xalign 0.5:
                                        add "gui/icons/icon_career.png" yalign 0.5
                                        text "Max" alt "" yalign 0.5 style "ui_text"
                                    $ self_voicing_progressbar = "career: " + "Max"
                               # button:
                               #     style "empty"
                               #     action NullAction()
                               #     keyboard_focus False
                               #     alt self_voicing_progressbar
                else:

                    frame:
                        style "invisible_frame"
                        xysize (536, 47)
                        if not IN_EVENT_WITH:
                            $ valid_activities = [(valid_activity, valid_activity.icon, valid_activity.display_name) for valid_activity in Activity.valid_activities()]
                            frame:
                                background Frame("gui/actions_box.png", Borders(10, 10, 10, 10)) xalign 0.5
                                xysize (450, 70)
                            hbox:
                                xalign 0.5
                                ypos 40
                                vbox:
                                    hbox spacing 5:
                                        for (action_object, action_icon, action_display_name) in valid_activities:
                                        # for a in Activity.valid_activities():
                                            imagebutton:
                                                auto f"button_{action_icon} %s"
                                                hovered SetScreenVariable("helper", (action_display_name, "activity"))
                                                unhovered SetScreenVariable("helper", False)
                                                action [SetScreenVariable("helper", False), Return(action_object)]
                                                tooltip action_object
                                                alt action_display_name
                                          #      auto "button_" + a.icon + " %s"
                                         #       hovered [SetScreenVariable("helper", ((640,625), a.display_name, "activity")), SetVariable("uitooltip", a.get_tooltip())]
                                        #        unhovered [SetScreenVariable("helper", False), SetVariable("uitooltip", "")]
                                        #        action [SetScreenVariable("helper", False), SetVariable("uitooltip", ""), Return(a)]


                                         #       alt a.display_name
                                        #    if isinstance(a, BaseActivity) and helper and helper[1] == a.display_name:
                                        #        $ uitooltip = a.get_tooltip()
                    frame:
                        style "invisible_frame"
                        xysize (218, 47)

                frame:
                    xysize (80, 80)
                    style "invisible_frame"
                    imagebutton auto "gui/phone/ico_story_%s.png":
                        align (0.5, 0.5)
                        if renpy.get_screen(["room", "story_tracker", "map", "housemap"]):
                            action ToggleScreen("story_tracker")
                        else:
                            sensitive False
                        alt "story tracker"

                    if IN_EVENT_WITH:
                        text "❗" align (0.5, 0.5) size 30 color "#96AEBE" outlines [(2, "#fff", 0, 0) ] alt ""
                        $ path_icon = "gui/action_icons/button_" + IN_EVENT_WITH + ".png"
                        if renpy.exists(path_icon):
                            add "gui/phone/ico_phone_insensitive.png" align (0.5, 0.5)
                            add path_icon align (0.5, 0.5)
   #     vbox:
   #         align (0.5,0.17)
   #         if helper and helper_type == "activity":
   #             text helper_name size 23 font "exo2_regular" color "#fff" outlines [(1, "#0099ff", 0, 0)] xalign 0.5
   #     if uitooltip:
    #        hbox:
     #           xalign 0.5
     #           ypos 25
     #           text " ".join(uitooltip) color "#fff"

        if not persistent.new_ui:
            use tooltip_old_ui

screen quick_menu():
    variant "modded_screen"
    zorder 100
    hbox:
        style_prefix "quick"
        xalign 0.5
        yalign 1.0

        textbutton _("Back") action Rollback()

        textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
        textbutton _("Auto") action Preference("auto-forward", "toggle")

        textbutton _("Load") action ShowMenu("load")
        textbutton _("Save") action ShowMenu("game_save")
        textbutton _("MAIN MENU") action [Hide("escape_menu"), MainMenu(confirm=True)]

screen timeui:
    zorder 1
    key "K_ESCAPE" action Hide("timeui")
    key "mouseup_3" action Hide("timeui")

    frame xysize (218, 200) style "overlay_ui_frame":
        xpos 144 ypos 67
        has vbox spacing 5
        hbox spacing 1.5 style_prefix "ui":

            frame xsize 50 yfill True:
                viewport id "minimenu":
                    draggable True
                    mousewheel True
                    has vbox

                    for hour in timeuimod:
                        if hour == game.hour:
                            textbutton "{b}%s{/b}" % hour action SetVariable("game.hour", hour) text_size 20 style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 30
                        else:
                            textbutton "%s" % hour action SetVariable("game.hour", hour) text_size 20 style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 30
                vbar value YScrollValue("minimenu") xsize 5 xpos 33

            frame xsize 50 yfill True:
                has vbox xalign 0.5
                imagebutton auto "mod/images/bt_day_1_%s.png" action SetVariable("game.week_day", 1)
                imagebutton auto "mod/images/bt_day_2_%s.png" action SetVariable("game.week_day", 2)
                imagebutton auto "mod/images/bt_day_3_%s.png" action SetVariable("game.week_day", 3)
                imagebutton auto "mod/images/bt_day_4_%s.png" action SetVariable("game.week_day", 4)
                imagebutton auto "mod/images/bt_day_5_%s.png" action SetVariable("game.week_day", 5)
                imagebutton auto "mod/images/bt_day_6_%s.png" action SetVariable("game.week_day", 6)
                imagebutton auto "mod/images/bt_day_7_%s.png" action SetVariable("game.week_day", 7)
            frame xsize 50 yfill True:
                viewport id "minimenu1":
                    draggable True
                    mousewheel True
                    has vbox

                    for date in dateuimod:
                        if date == game.day:
                            textbutton "{b}%s{/b}" % date action SetVariable("game.day", date) text_size 20 style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 30
                        else:
                            textbutton "%s" % date action SetVariable("game.day", date) text_size 20 style "cheats_button" text_xalign 0.5 text_yalign 0.63 xsize 30
                vbar value YScrollValue("minimenu1") xsize 5 xpos 33

            frame xsize 50 yfill True:
                has vbox spacing 20
                xalign 0.5
                yalign 0.5
                imagebutton auto "mod/images/icon_spring_%s.png" action SetVariable("game.season", 0)
                imagebutton auto "mod/images/icon_summer_%s.png" action SetVariable("game.season", 1)
                imagebutton auto "mod/images/icon_fall_%s.png" action SetVariable("game.season", 2)
                imagebutton auto "mod/images/icon_winter_%s.png" action SetVariable("game.season", 3)
        textbutton "Close" action Hide("timeui") ypos 30 style "cheats_button" text_xalign 0.5 text_yalign 0.63

screen needui:
    zorder 1
    key "K_ESCAPE" action Hide("needui")
    key "mouseup_3" action Hide("needui")
    frame xysize (297, 235) style "overlay_ui_frame":
        xpos 372 ypos 67

        has vbox spacing 5
        if hero.hunger.min == 0:
            textbutton "God mode: OFF" action [Function(cheat_god_mode, 8)] style "cheats_button" text_xalign 0.5 text_yalign 0.63
        else:
            textbutton "God mode: ON" action [Function(cheat_god_mode, 0)] style "cheats_button" text_xalign 0.5 text_yalign 0.63
        textbutton "Max All" action [Function(cheat_need)] style "cheats_button" text_xalign 0.5 text_yalign 0.63
        hbox spacing 28 xalign 0.5:
            for need in sorted(hero.get_needs(), key=lambda x: x.name):
                vbox spacing 15:
                    textbutton "+" action [Function(cheat_need_plus, need)] xsize 40 text_size 30 style "cheats_button" text_xalign 0.5 text_yalign 0.63
                    add need.icon xalign 0.5 yalign 0.5
                    textbutton "-" action [Function(cheat_need_min, need)] xsize 40 text_size 30 style "cheats_button" text_xalign 0.5 text_yalign 0.63

        textbutton "Close" action Hide("needui") ypos 30 style "cheats_button" text_xalign 0.5 text_yalign 0.63

screen attrui:
    zorder 1
    key "K_ESCAPE" action Hide("attrui")
    key "mouseup_3" action Hide("attrui")
    frame xysize (297, 150) style "overlay_ui_frame":
        xpos 679 ypos 67
        has vbox spacing 5
        hbox spacing 36 xalign 0.5:
            $ attrs = sorted(cheat_get_attributes(hero), key=lambda x: x.name)
            $ cnt = len(attrs)
            for attr in attrs:
                vbox spacing 15:
                    textbutton "+" action [Function(cheat_attribute, attr, 10)] sensitive not attr.is_max xsize 40 text_size 30 style "cheats_button" text_xalign 0.5 text_yalign 0.63
                    add attr.icon xalign 0.5 yalign 0.5
                    textbutton "-" action [Function(cheat_attribute, attr, -10)] sensitive not attr.is_min xsize 40 text_size 30 style "cheats_button" text_xalign 0.5 text_yalign 0.63

        textbutton "Close" action Hide("attrui") ypos 30 style "cheats_button" text_xalign 0.5 text_yalign 0.63

init -9 python:

    def cheat_has_traits(owner):
        if isinstance(owner, Hero):
            return False
        if owner.traits is None:
            return False
        else:
            return not owner.traits.all_known

# will increment by 1 # IncrementVariable("clothesCount")
# former way of doing it # SetVariable("clothesCount", clothesCount + 1)
    def cheat_eslc(attr, increment):
        if attr == "minus":
            emma.sexperience = emma.sexperience - 5
        if attr == "addme":
            emma.sexperience = emma.sexperience + 5
        esizelc = emma.sexperience + emma.flags.loose
        myround = 5 * round(esizelc/5)
        emma.flags.loose = myround - emma.sexperience
        return # return base * round(x/base)

    def cheat_traits(owner):
        if owner.traits is not None:
            owner.traits.discover_all()

    def cheat_showdown(owner):
        tgt = cheat_find_target(owner)
        tgt.sexperience.last = game.days_played

    def cheat_imissyou(owner):
        tgt = cheat_find_target(owner)
        tgt.sexperience.last = game.days_played
        tgt.love.val = 10
        if tgt.love.max < 50:
            tgt.love.max = 200
            tgt.sub.max = 200
        tgt.flags.gone_forever = False
        tgt.is_gone_forever = False
        for harem in owner.get_harems():
            harem.apologize(owner.id)
        tgt.unhide()
        hero.smartphone_contacts.append(owner.id)
        storytracker.refresh()

    def cheat_achiev(owner=None):
        # tgt = cheat_find_target(owner)   
        if owner == "enabng":
            for ach in Achievement.all_achievements:
                Achievement.all_achievements[ach].grant()
        else:
            for ach in Achievement.all_achievements: Achievement.all_achievements[ach].clear()
        achievement.sync()

    def cheat_sexperience(owner):
        tgt = cheat_find_target(owner)
        tgt.sexperience +=5

    def cheat_need_min(need=None):
        if need is None:
            for need in hero.get_needs():
                need -= 1
        else:
            need -= 1
        return
    def cheat_need_plus(need=None):
        if need is None:
            for need in hero.get_needs():
                need += 1
        else:
            need += 1
        return

label chores_cheat:
$ game.set_flag("chores",75,"week","+")
return

label work_cheat:
$ game.set_flag("worksatisfaction",50,mod="+")
return

##game breaking "use it at own yown risk"
label band_cheat:
$ game.set_flag("bandpractice",10,mod="+")
return

label investigation_cheat:
$ game.flags.workinvestigation += 10
return
##
