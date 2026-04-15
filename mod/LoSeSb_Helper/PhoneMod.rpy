screen smartphone(char=None, selected_screen="home"):
# game\cl\labels_ui
    predict False
    variant "modded_screen"

    key ["K_ESCAPE", "mouseup_3", "pad_b_press"] action Hide("smartphone")
    on "show" action [Hide("story_tracker"), Function(hide_people)]
    on "hide" action Function(show_people)
    default selected_char = char
    default smartphone_screen = selected_screen
    default hide_back = False

    python:
        try :
            testme = ''.join(hero.smartphone_contacts)
            pass
        except:
            hero.smartphone_contacts.clear()
            hero.smartphone_contacts = ['aletta', 'alexis', 'angela', 'anna', 'audrey', 'ayesha', 'camila', 'cassidy', 'cherie', 'emma', 'hanna', 'harmony', 'kleio', 'kylie', 'lavish', 'lexi', 'minami', 'morgan', 'palla', 'samantha', 'sasha', 'shiori', 'amy', 'kat', 'reona']

    $ hero_contacts = [k for k, v in sorted({i: Person.find(i).name for i in hero.smartphone_contacts if Person.find(i)}.items(), key=lambda x: x[1])]

    if phone_show_hero:
        add hero.layered_image() align (0.3, 1.0)

    if not hide_back and not renpy.variant([ "touch", "android" ]):
        button pos (0, 0) xysize (730, 720) action Hide("smartphone") style "invisible_button" keyboard_focus False
        button pos (1100, 0) xysize (180, 720) action Hide("smartphone") style "invisible_button" keyboard_focus False
    frame:
        style_prefix "smartphone_navigation"
        align (0.75, 0.7)
        xysize (313, 573)
        if smartphone_screen == "home":
            background "gui/phone/phone_bg_home.png"
            vbox:
                xalign 0.5
                ypos 75
                ysize 350
                spacing 10
                hbox:
                    # yalign 0.0
                    # spacing 10
                    imagebutton auto "gui/phone/ico_char_%s.png" action SetScreenVariable("smartphone_screen", "character") alt "character" tooltip "" default_focus check_controller()
                    imagebutton auto "gui/phone/ico_contacts_%s.png" action SetScreenVariable("smartphone_screen", "contacts") alt "contacts" tooltip ""
                    imagebutton auto "gui/phone/ico_calendar_%s.png" action SetScreenVariable("smartphone_screen", "calendar") alt "calendar" tooltip ""
                hbox:
                    # yalign 0.0
                    # spacing 10
                    if not bool(game.active_date):
                        imagebutton auto "gui/phone/ico_call_%s.png" action SetScreenVariable("smartphone_screen", "call") alt "call" tooltip ""
                        imagebutton auto "gui/phone/ico_messages_%s.png" action SetScreenVariable("smartphone_screen", "text") alt "text" tooltip ""
                    else:
                        imagebutton auto "gui/phone/ico_call_%s.png" action None
                        imagebutton auto "gui/phone/ico_messages_%s.png" action None
                    imagebutton auto "gui/phone/ico_services_%s.png" action SetScreenVariable("smartphone_screen", "services") alt "services" tooltip ""
                hbox:
                    # yalign 0.0
                    # spacing 10
                    imagebutton auto "gui/phone/ico_wiki_%s.png" action SetScreenVariable("smartphone_screen", "wiki") alt "wiki" tooltip ""
                    if not game.flags.cheat or config.developer:
                        imagebutton auto "gui/phone/ico_achievements_%s.png" action SetScreenVariable("smartphone_screen", "achievements") alt "achievements" tooltip ""
                        for i in range(1):
                            null:
                                width 80
                                height 80
                    else:
                        for i in range(2):
                            null:
                                width 80
                                height 80
                hbox:
                    # yalign 0.0
                    # spacing 10
                    for i in range(3):
                        null:
                            width 80
                            height 80
                hbox:
                    # yalign 0.0
                    # spacing 10
                    for i in range(2):
                        null:
                            width 80
                            height 80
                    if CHEAT:
                        imagebutton auto "gui/phone/ico_cheat_on_%s.png" action [SetVariable("CHEAT", False), Function(cheat_achiev,"enabng")] alt "cheat is on" tooltip "UNLOCKED!!"
                    else:
                        if not game.flags.cheat:
                            imagebutton auto "gui/phone/ico_cheat_off_%s.png" action [SetScreenVariable("smartphone_screen", "cheats"), Function(cheat_achiev)] alt "open cheat screen" tooltip "LOCKED!!"
                        else:
                            imagebutton auto "gui/phone/ico_cheat_off_%s.png" action SetVariable("CHEAT", True) alt "cheat is off" tooltip ""

        elif smartphone_screen == "wiki":
            background "gui/phone/phone_bg_bar.png"
            label "Wiki" pos (26, 30)
            frame:
                style "invisible_frame"
                pos (1, 85)
                maximum (290, 370)
                vbox spacing 5 xoffset 10:
                    text "Hello,"
                    text "If you need help, you can visit the game's wiki page for detailed information and tips."
                    text ""
                    text "You can do so by clicking on the button below."

                vbox:
                    spacing 3
                    pos (0, 400)
                    yanchor "bottom"
                    box_reverse True
                    textbutton "Back" action SetScreenVariable("smartphone_screen", "home") default_focus check_controller()
                    textbutton "Open web wiki" action OpenURL("https://wiki.andrealphusgames.com/wiki/Love_%26_Sex")
                    textbutton _("Open/RETR PDF wiki") action OpenURL("https://gofile.io/d/LOMaY5")

        elif smartphone_screen == "achievements":
            background "gui/phone/phone_bg_bar.png"
            label f"Achievements ({round((Achievement.total_unlocked / Achievement.total) * 100)}%)" pos (26, 30)
            frame:
                style "invisible_frame"
                pos (1, 85)
                maximum (290, 370)
                hbox:
                    viewport id "achievements":
                        draggable True
                        mousewheel True
                        xysize (270, 370)
                        has vbox spacing 5
                        for ach_dict in Achievement.all_sorted_achievements:
                            for ach in ach_dict:
                                vbox:
                                    hbox:
                                        frame:
                                            style "empty"
                                            xysize (64, 64)
                                            add ach_dict[ach].image xoffset 5
                                            button:
                                                style "empty"
                                                action NullAction()
                                                keyboard_focus False
                                                alt f'{ach_dict[ach].name} {" unlocked" if ach_dict[ach].has() else " locked"} : {ach_dict[ach].description}'
                                        vbox:
                                            xsize 195
                                            textbutton ach_dict[ach].name:
                                                style "empty"
                                                text_size 18
                                                xpos 9
                                                text_bold True
                                                action NullAction()
                                                keyboard_focus False
                                                alt f'{ach_dict[ach].name} {" unlocked" if ach_dict[ach].has() else " locked"} : {ach_dict[ach].description}'
                                            textbutton ach_dict[ach].description:
                                                style "empty"
                                                text_size 17
                                                xoffset 9
                                                xalign 0.0
                                                text_italic True
                                                action NullAction()
                                                alt f'{ach_dict[ach].name} {" unlocked" if ach_dict[ach].has() else " locked"} : {ach_dict[ach].description}'
                                    null height 2
                                    add "gui/phone/phone_divider.png" xpos 5
                    use scrollbar_phone("achievements")
                textbutton "Back" action SetScreenVariable("smartphone_screen", "home") ypos 375 default_focus check_controller()

        elif smartphone_screen == "cheats":
            background "gui/phone/phone_bg_bar.png"
            label "Cheat" pos (26, 30)
            frame:
                style "invisible_frame"
                pos (1, 85)
                maximum (290, 370)

                text "Usually enabling cheats will disable the New Game+ and Achievements for this game's save.\nIf you want to unlock Achievements again, you need to start a new game and play without cheats.\nBut thanks to this magic artifact by Mr Who you will not have to worry anymore!!\nThanks for your kindness." pos 10,0
                vbox:
                    spacing 3
                    pos (0, 400)
                    yanchor "bottom"
                    box_reverse True
                    textbutton "Back" action SetScreenVariable("smartphone_screen", "home") default_focus check_controller()
                    textbutton "I understand" action [SetVariable("CHEAT", True), SetScreenVariable("smartphone_screen", "home")] # , SetVariable("game.flags.cheat", True)

        elif smartphone_screen == "character":
            background "gui/phone/phone_bg_bar.png"
            python:
                hero_birthday_display_name = hero.birthday_display_name
            if hero.is_female:
                add "bree smartphone" pos (100, 85)
            else:
                add "mike smartphone" pos (100, 85)
            $ luck_value = 3 + hero.luck.val
            # add f"gui/icons/icon_clover_small_{luck_value}.png" pos 250, 75 size 25,25
            # if hero.is_male:
            #     if hero.stamina:
            #         add "gui/icons/icon_stamina_small_male.png" pos 220, 75
            #     else:
            #         add "gui/icons/icon_stamina_small_male.png" pos 220, 75 matrixcolor SaturationMatrix(0)
            # else:
            #     if hero.stamina:
            #         add "gui/icons/icon_stamina_small_female.png" pos 220, 75
            #     else:
            #         add "gui/icons/icon_stamina_small_female.png" pos 220, 75 matrixcolor SaturationMatrix(0)
            #     if hero.flags.pill:
            #         add "gui/icons/icon_pill_small.png" pos 190, 75
            # $ heroname_ui = f"{hero.name.upper()} {hero.family_name.upper()}"
            # label text_tag_resize(heroname_ui, 230, style.smartphone_label_text.size) pos 26,30 xmaximum 230 ymaximum 20 text_layout "nobreak"
            # text f"{hero.age + hero.flags.age_increase}" pos 249,41 alt ""
            # text hero.status.capitalize() pos 30,70 alt ""
            # label "Birthday" text_size 21 pos 30,85 alt ""
            # text hero.birthday_display_name pos 30,114 alt ""
            # $ character_self_voicing = f"{heroname_ui} . Status: {hero.status} . Birthday: {hero.birthday_display_name}"
            add f"gui/icons/icon_clover_small_{luck_value}.png" pos (250, 75) size (25, 25)
            if hero.stamina:
                add f"gui/icons/icon_stamina_small_{hero.gender}.png" pos (220, 75)
            else:
                add f"gui/icons/icon_stamina_small_{hero.gender}.png" pos (220, 75) matrixcolor SaturationMatrix(0)
            if hero.flags.pill:
                add "gui/icons/icon_pill_small.png" pos 190, 75
            $ heroname_ui = f"{hero.name.upper()} {hero.family_name.upper()}"
            label text_tag_resize(heroname_ui, 222, style.smartphone_label_text.size) pos (26, 30) maximum (220, 20) text_layout "nobreak"
            text f"{hero.age + hero.flags.age_increase}" size 18 pos (249, 41) alt ""
            text hero.status.capitalize() pos (30, 70) alt ""
            label "Birthday" text_size 21 pos (30, 85) alt ""
            text hero_birthday_display_name pos (30, 114) alt ""
            $ character_self_voicing = f"{heroname_ui} . Status: {hero.status} . Birthday: {hero_birthday_display_name}"
            $ character_self_voicing += f". luck: {luck_value}. stamina: {'ready' if hero.stamina else 'unready'}"
            frame:
                style "invisible_frame"
                pos (1, 130)
                xysize (290, 370)
                has vbox
                yalign 1.0
                spacing 3
                vbox:
                    box_reverse True
                    spacing 3
                    xpos 20
                    xmaximum 270
                    $ attr_bar_ui = None
                    if hero.is_male and Person.is_not_hidden("minami"):
                        $ attr_bar_ui = minami.siscon.for_ui()
                    elif hero.is_female:
                        $ attr_bar_ui = hero.morality.for_ui()
                    if attr_bar_ui is not None:
                        hbox:
                            align (0.0, 1.0)
                            spacing 5
                            add attr_bar_ui['icon']
                            frame:
                                style "invisible_frame"
                                xysize (220, 28)
                                bar:
                                    value attr_bar_ui['vbar']['value']
                                    range attr_bar_ui['vbar']['range']
                                    left_bar "gui/phone/bar_full.png"
                                    right_bar "gui/phone/bar_empty.png"
                                    ymaximum 21
                                bar:
                                    value attr_bar_ui['lbar']['value']
                                    range attr_bar_ui['lbar']['range']
                                    left_bar f"gui/phone/bar_{attr_bar_ui['lbar']['left']}.png"
                                    right_bar f"gui/phone/bar_{attr_bar_ui['lbar']['right']}.png"
                                    ymaximum 21
                                text attr_bar_ui['text'] align (0.5, 0.5) size 16 alt ""
                                if attr_bar_ui['lock']:
                                    add "gui/icons/icon_lock.png" align (0.87, 0.5)
                                $ character_self_voicing += f". {replace_tags_alt(attr_bar_ui['icon'])} {attr_bar_ui['text']} {' is Lock' if attr_bar_ui['lock'] else ''}"

                    if any(hero.skills):
                        $ t = ", ".join([s.display_name for s in hero.skills])
                        text "{b}Skills:{/b} [t]" size 16 alt ""
                        $ character_self_voicing += f". Skills: {t}"

                    if game.flags.ngplus and hero.min_sexperience < hero.sexperience:
                        text "{b}Sexperience:{/b} [hero.sexperience] ([hero.min_sexperience])" alt ""
                        $ character_self_voicing += f". Sexperience: {hero.sexperience} ({hero.min_sexperience})"
                    else:
                        text "{b}Sexperience:{/b} [hero.sexperience]" alt ""
                        $ character_self_voicing += f". Sexperience: {hero.sexperience}"

                    if hero.children:
                        text "{b}Children:{/b} [hero.children]" alt ""
                        $ character_self_voicing += f". Children: {hero.children}"


                    $ job_day = game.flags.job_day
                    if not job_day:
                        if hero.is_male and not game.flags.fired:
                            if game.flags.isceo:
                                $ job_day = "CEO"
                            elif game.flags.promoted:
                                $ job_day = "Manager"
                            else:
                                $ job_day = "Code Monkey"
                        else:
                            $ job_day = "Unemployed"
                    if Room.find(job_day) is not None:
                        $ job_day = Room.find(job_day).display_name
                    $ job_night = game.flags.job_night
                    if hero.is_female:
                        if not job_night:
                            $ job_night = "Unemployed"
                        if Room.find(job_night) is not None:
                            $ job_night = Room.find(job_night).display_name
                        text "{b}Job (night):{/b} [job_night]" alt ""
                    $ character_self_voicing += f". Job (night): {job_night}"
                    text "{b}Job (day):{/b} [job_day]" alt ""
                    $ character_self_voicing += f". Job (day): {job_day}"

                    if hero.is_female:
                        text "{b}Sex:{/b} Female" alt ""
                        if hero.is_visibly_pregnant or [guy for guy in Guy.all() if guy.flags.toldpreg]:
                            text "{b}Fertility:{/b} Pregnant" alt ""
                            $ character_self_voicing += f". Fertility: Pregnant"
                        else:
                            text "{b}Fertility:{/b} [hero.fertility]%" alt ""
                            $ character_self_voicing += f". Fertility: {hero.fertility}%"
                    else:
                        text "{b}Sex:{/b} Male" alt ""

                    button:
                        style "empty"
                        action NullAction()
                        keyboard_focus False
                        alt character_self_voicing
                vbox:
                    yalign 1.0
                    text " "
                    textbutton "Back" action [SetScreenVariable("selected_char", None), SetScreenVariable("smartphone_screen", "home")] default_focus check_controller()

        elif smartphone_screen == "calendar":
            $ hero_agenda = hero.calendar.get_agenda()
            background "gui/phone/phone_bg_bar.png"
            label "Appointments" pos (26, 30)
            frame:
                style "invisible_frame"
                pos (1, 85)
                maximum (290, 370)
                hbox:
                    viewport id "calendar":
                        draggable True
                        mousewheel True
                        xysize (270, 370)
                        has vbox spacing 5
                        for entry in hero_agenda:
                            frame:
                                style "empty"
                                ysize 50
                                vbox:
                                    hbox:
                                        xfill True
                                        text entry.day size 19 xoffset 18 xalign 0.0 italic True alt ""
                                        text entry.hour size 19 xoffset -18 xalign 1.0 italic True alt ""
                                    text text_tag_resize(entry.name, 350, 19) xpos 18 alt "" # entry.name size 19
                                    null height 2
                                    add "gui/phone/phone_divider.png" xpos 5
                                button:
                                    style "empty"
                                    action NullAction()
                                    keyboard_focus False
                                    alt f'{entry.name}: {find_full_day_name(entry.day)} {entry.hour}'
                    use scrollbar_phone("calendar")
                textbutton "Back" action SetScreenVariable("smartphone_screen", "home") ypos 375 default_focus check_controller()
        elif smartphone_screen == "services":
            python:
                cleaningservices_status = f'{"✔" if game.flags.cleaningservices else "❌"}'
                notexting_status = f'{"✔" if game.flags.noTexting else "❌"}'
                reminders_status = f'{"✔" if game.flags.reminders else "❌"}'
            background "gui/phone/phone_bg_bar.png"
            label "Services" pos (26, 30)
            frame:
                style "invisible_frame"
                pos (1, 85)
                xysize (290, 370)
                vbox spacing 5:
                    hbox:
                        spacing 0 # xsize 290
                        frame:
                            style "empty"
                            xysize (240, 40)
                            label text_tag_resize(" Cleaning ($100/week)", 240) align (0.0, 0.5) alt ""
                            button:
                                style "empty"
                                action ToggleVariable("game.flags.cleaningservices", True, False)
                                alt f'Cleaning ($100/week): {"On" if game.flags.cleaningservices else "Off"}'
                        textbutton cleaningservices_status align (1.0, 0.5) style "story_type_button" action ToggleVariable("game.flags.cleaningservices", True, False) alt f'Cleaning ($100/week): {"On" if game.flags.cleaningservices else "Off"}'

                    hbox:
                        spacing 0
                        frame:
                            style "empty"
                            xysize (240, 40)
                            label text_tag_resize(" Block text messages", 240) align (0.0, 0.5) alt ""
                            button:
                                style "empty"
                                action ToggleVariable("game.flags.noTexting", True, False)
                                alt f'Block text messages: {"On" if game.flags.noTexting else "Off"}'
                        textbutton notexting_status align (1.0, 0.5) style "story_type_button" action ToggleVariable("game.flags.noTexting", True, False) alt f'Block text messages: {"On" if game.flags.noTexting else "Off"}'
                    hbox:
                        spacing 0 # xsize 290
                        frame:
                            style "empty"
                            xysize (240, 40)
                            label text_tag_resize(" Reminder notifications", 240) align (0.0, 0.5) alt ""
                            button:
                                style "empty"
                                action ToggleVariable("game.flags.reminders", True, False)
                                alt f'Reminder notifications: {"On" if game.flags.reminders else "Off"}'
                        textbutton reminders_status align (1.0, 0.5) style "story_type_button" action ToggleVariable("game.flags.reminders", True, False) alt f'Reminder notifications: {"On" if game.flags.reminders else "Off"}'

                    text ""
                    if game.flags.hirePI:
                        textbutton text_tag_resize("Hire an Investigator", 270) action [ToggleScreen("smartphone"), Call("call_hire_PI")]
                textbutton "Back" action SetScreenVariable("smartphone_screen", "home") ypos 375 default_focus check_controller()
        elif smartphone_screen == "contacts":
            background "gui/phone/phone_bg_bar.png"
            label "Contacts" pos (26, 30)
            frame:
                style "invisible_frame"
                pos (1, 85)
                maximum (290, 370)
                hbox:
                    viewport id "contacts":
                        draggable True
                        mousewheel True
                        maximum (270, 370)
                        has vbox spacing 5
                        for i in hero_contacts:
                            use contact_name_line(i, True)
                        null height 2
                    use scrollbar_phone("contacts")
                textbutton "Back" action SetScreenVariable("smartphone_screen", "home") ypos 375 default_focus check_controller()
        elif not selected_char:
            background "gui/phone/phone_bg_bar.png"
            label "Contacts" pos (26, 30)
            frame:
                style "invisible_frame"
                pos (1, 85)
                maximum (290, 370)
                hbox:
                    viewport id "contacts":
                        draggable True
                        mousewheel True
                        maximum (270, 370)
                        has vbox spacing 5
                        if game.flags.angelaBlow:
                            textbutton "Mom" action [ToggleScreen("smartphone"), Call("angela_afterblow_call")]
                            textbutton "Dad" action [ToggleScreen("smartphone"), Call("angela_afterblow_dad_call")]
                            if game.flags.bruceNumber:
                                textbutton "Bruce (Bree's dad)" action [ToggleScreen("smartphone"), Call("angela_afterblow_bruce_call")]
                        for i in hero_contacts:
                            if smartphone_screen == "call":
                                if i not in Room.find(game.room).get_present_girls() and Person.find(i):
                                    if (not Conditioned.done_today("smartphone_call_" + i)
                                        or not Conditioned.done_today("smartphone_booty_call_" + i)
                                        and Room.has_tag(game.room, 'home')):
                                        use contact_name_line(i)
                            elif smartphone_screen == "text":
                                if (not Conditioned.done_today("smartphone_send_flirty_text_" + i) and hero.charm >= 15
                                    or not Conditioned.done_today("smartphone_send_dirty_text_" + i) and hero.charm >= 30
                                    or not Conditioned.done_today("smartphone_send_friendly_text_" + i)):
                                    use contact_name_line(i)
                            else:
                                use contact_name_line(i)
                        null height 2
                    use scrollbar_phone("contacts")
                textbutton "Back" action SetScreenVariable("smartphone_screen", "home") ypos 375 default_focus check_controller()

        else:
            $ info_self_voicing = f"{selected_char.name} . age: {selected_char.age + selected_char.flags.age_increase}"
            background "gui/phone/phone_bg_bar.png"
            $ charname_ui = f"{selected_char.name.upper()} {selected_char.family_name.upper()}"[0:13]
            label charname_ui pos (26, 30)
            text f"{selected_char.age + selected_char.flags.age_increase}" pos (248, 38) alt ""
            if smartphone_screen != "job_change":
                text selected_char.status.capitalize() pos (30, 70) alt ""
                $ info_self_voicing += f". Status: {selected_char.status}"

            if smartphone_screen == "contact_hub":
                if smartphone_screen not in ["manage", "job_change"]:
                    add f"{selected_char.id} smartphone" pos (100, 85)
                    if selected_char.flags.pill and (selected_char.sub >= 75 or selected_char.love >= 150) and selected_char.sexperience > 1:
                        add "gui/icons/icon_pill_small.png" pos (250, 75)
                        $ info_self_voicing += ". Take contraceptives pill"
                    if selected_char.flags.birthdayknown:
                        hbox:
                            spacing 4
                            pos (30, 85)
                            label "Birthday:" text_size 21 align (0.5, 0.5)
                            text selected_char.birthday_display_name align (0.5, 0.6) alt ""
                        $ info_self_voicing += f". Birthday: {selected_char.birthday_display_name}"
                vbox:
                    yanchor "bottom"
                    ypos 500
                    spacing 4
                    vbox:
                        spacing 3
                        xpos 6
                        box_reverse True
                        frame:
                            style "invisible_frame"
                            maximum (290, 370)
                            vbox:
                                # box_reverse True
                                xpos 10
                                yalign 1.0
                                if selected_char.traits is not None:
                                    $ traits = ", ".join([t.replace("_", " ").capitalize() for t in sorted(selected_char.traits.known)]) #  selected_char.traits.known])
                                if len(traits) > 0:
                                    vbox:
                                        xpos 10
                                        xsize 220
                                        spacing -7
                                        label "Traits" text_size 21
                                        text traits alt ""
                                        $ info_self_voicing += f". Traits: {traits}"
                                null height 10
                                for attr in selected_char.get_attributes():
                                    if attr.visible():
                                        $ n = attr.scaled_val()
                                        $ m = attr.max
                                        $ mr = attr.scale
                                        $ change_love_icon = isinstance(attr, Love) and bool(selected_char.get_attention_needed())
                                        if change_love_icon:
                                            text f"A date or a hot coffee should soften {selected_char.possessive_adjective} up." size 13 italic True alt ""
                                        hbox:
                                            yalign 1.0
                                            spacing 4
                                            frame:
                                                style "invisible_frame"
                                                xysize (30, 30)
                                                if change_love_icon:
                                                    add "gui/icons/icon_love_angry.png" align (0.5, 0.5)
                                                else:
                                                    add attr.get_icon() align (0.5, 0.5)
                                            frame:
                                                style "invisible_frame"
                                                xysize (220, 28)
                                                bar value n range 100 left_bar "gui/phone/bar_full.png" right_bar "gui/phone/bar_empty.png" ymaximum 21
                                                bar value m range mr left_bar "gui/phone/bar_thru.png" right_bar "gui/phone/bar_locked.png" ymaximum 21
                                                text "[n]%" align (0.5, 0.5) size 16 alt ""
                                                $ info_self_voicing += f". {replace_tags_alt(attr.get_icon())}: {n}% {' is Lock' if attr.is_max else ''}"
                                                if attr.is_max and n < 100:
                                                    add "gui/icons/icon_lock.png" align (0.87, 0.5)

                            button:
                                style "empty"
                                action NullAction()
                                keyboard_focus False
                                alt info_self_voicing
                    vbox:
                        spacing 3
                        xpos 6
                        $ hub_buttons = []
                        if selected_char not in Room.find(game.room).get_present_girls() and not selected_char.hidden:
                            if ((not Conditioned.done_today("smartphone_call_" + selected_char.id)
                            or not Conditioned.done_today("smartphone_booty_call_" + selected_char.id)
                            and Room.has_tag(game.room, 'home'))
                            and not bool(game.active_date)):
                                textbutton "Call" action [SetScreenVariable("smartphone_screen", "call")] idle_background "gui/phone/empty_short_idle.png" hover_background "gui/phone/empty_short_hover.png" insensitive_background "gui/phone/empty_short_insensitive.png" xminimum 275

                            if (((not Conditioned.done_today(f"smartphone_send_flirty_text_{selected_char.id}") and hero.charm >= 15
                            or not Conditioned.done_today(f"smartphone_send_dirty_text_{selected_char.id}") and hero.charm >= 30
                            or not Conditioned.done_today(f"smartphone_send_friendly_text_{selected_char.id}")
                            and not bool(game.active_date)))):
                                $ hub_buttons.append("text")
                        for i in hub_buttons:
                            textbutton i.capitalize() action [SetScreenVariable("smartphone_screen", i)]
                        if selected_char.flags.managecareer:
                            textbutton "Manage" action [SetScreenVariable("smartphone_screen", "manage")]
                        textbutton "Back" action [SetScreenVariable("selected_char", None), SetScreenVariable("smartphone_screen", "contacts")] default_focus check_controller()

            elif smartphone_screen == "call":
                add f"{selected_char.id} smartphone" pos (100, 85)
                vbox:
                    spacing 3
                    xpos 6
                    yalign 0.83
                    if selected_char not in Room.find(game.room).get_present_girls() and not selected_char.hidden:
                        if not Conditioned.done_today(f"smartphone_call_{selected_char.id}"):
                            textbutton "Call" action [ToggleScreen("smartphone"), Call("smartphone_call", selected_char)]
                        if (selected_char.id not in ["bree", "sasha", "minami"] or (selected_char.id in ("lexi", "samantha") and Person.find(selected_char.id).flags.schedule != "harem")) and not Conditioned.done_today(f"smartphone_booty_call_{selected_char.id}") and Room.has_tag(game.room, 'home') and game.room != "housemap" and hero.stamina:
                            textbutton "Booty call" action [ToggleScreen("smartphone"), Call("smartphone_booty_call", selected_char)]
                    textbutton "Back" action [SetScreenVariable("smartphone_screen", "contact_hub")] default_focus check_controller()

            elif smartphone_screen == "text":
                add f"{selected_char.id} smartphone" pos (100, 85)
                vbox:
                    spacing 3
                    xpos 6
                    yalign 0.85
                    if selected_char not in Room.find(game.room).get_present_girls() and not selected_char.hidden:
                        if not Conditioned.done_today(f"smartphone_send_flirty_text_{selected_char.id}") and hero.charm >= 15 and not selected_char.flags.noFlirtyText and selected_char.flags.kiss >= 1:
                            textbutton "Send sexy text" action [ToggleScreen("smartphone"), Call("smartphone_send_flirty_text", selected_char)]
                        if not Conditioned.done_today(f"smartphone_send_dirty_text_{selected_char.id}") and hero.charm >= 30 and not selected_char.flags.noDirtyText and selected_char.sexperience >= 1:
                            textbutton "Send dirty text" action [ToggleScreen("smartphone"), Call("smartphone_send_dirty_text", selected_char)]
                        if not Conditioned.done_today(f"smartphone_send_friendly_text_{selected_char.id}") and not selected_char.flags.noFriendlyText:
                            textbutton text_tag_resize("Send friendly text", 270) action [ToggleScreen("smartphone"), Call("smartphone_send_friendly_text", selected_char)]
                    textbutton "Back" action [SetScreenVariable("smartphone_screen", "contact_hub")] default_focus check_controller()

            elif smartphone_screen == "manage":
                text "{b}Job{/b}" pos (26, 100)
                if selected_char.flags.job and selected_char.flags.job in JOBS:
                    text JOBS[selected_char.flags.job].name pos (26, 130)
                else:
                    text "None" pos (26, 130)
                vbox:
                    spacing 3
                    xpos 6
                    yalign 0.85
                    textbutton "Look for jobs" action [Call("smartphone_look_for_jobs", selected_char)]
                    textbutton "Change jobs" action [SetScreenVariable("smartphone_screen", "job_change")]
                    textbutton "Back" action [SetScreenVariable("smartphone_screen", "contact_hub")] default_focus check_controller()

            elif smartphone_screen == "job_change":
                python:
                    jobs = []
                    alljobs = AVAILABLE_JOBS.get(selected_char.id)
                    if not alljobs:
                        alljobs = []
                        AVAILABLE_JOBS[selected_char.id] = []
                    for job in alljobs:
                        jobs.append(job)
                frame:
                    style "invisible_frame"
                    pos (1, 85)
                    maximum (290, 370)
                    hbox:
                        viewport id "job_change":
                            draggable True
                            mousewheel True
                            xmaximum 270
                            has vbox
                            spacing 3
                            xpos 6
                            yalign 0.85
                            for job in jobs:
                                if selected_char.flags.job == job:
                                    textbutton text_tag_resize(JOBS[job].name, 270)
                                else:
                                    textbutton text_tag_resize(JOBS[job].name, 270) action [SetScreenVariable("smartphone_screen", "manage"), Call("smartphone_set_job", selected_char, job)]

                        use scrollbar_phone("job_change")
                    textbutton "Back" action [SetScreenVariable("smartphone_screen", "manage")] ypos 370 default_focus check_controller()
