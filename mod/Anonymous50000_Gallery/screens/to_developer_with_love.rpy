##  This Is How You'll Fall In Love With A Developer  ##
label hour_selection_dump(fixed_hour=None):
# game\cl\labels_appointment
    if isinstance(fixed_hour, int):
        $ fixed_hour = [fixed_hour]
    elif fixed_hour is None:
        $ fixed_hour = [14, 20]
    if game.hour in fixed_hour:
        return ("Now", ("now", 0))
    elif game.hour < max(fixed_hour):
        return ("Today", (game.days_played, game.week_day))
    return

label tomorrow_selection_dump(fixed_season=None):
    if fixed_season:
        if isinstance(fixed_season, basestring):
            $ fixed_season = [fixed_season]
        $ future_season = game.calendar.get_future_season(game.days_played + 1)
        if future_season in fixed_season:
            if game.week_day != 7:
                $ tomorrow = ("Tomorrow", (game.days_played + 1, game.week_day + 1))
                $ start = 1
            else:
                $ tomorrow = ("Tomorrow", (game.days_played + 1, 1))
                $ start = 2
        else:
            $ start = game.week_day
            $ tomorrow = None
    else:
        if game.week_day != 7:
            $ tomorrow = ("Tomorrow", (game.days_played + 1, game.week_day + 1))
            $ start = 1
        else:
            $ tomorrow = ("Tomorrow", (game.days_played + 1, 1))
            $ start = 2
    return (tomorrow, start)

label end_of_week_selection_dump(starting_day, fixed_season=None):
    $ other_week_days = []
    python:
        if fixed_season:
            if isinstance(fixed_season, basestring):
                fixed_season = [fixed_season]
            if game.week_day + 2 <= 7:
                for i in range(game.week_day + 2, 8):
                    if game.calendar.get_future_season(game.days_played - game.week_day + i) in fixed_season:
                        other_week_days.append((f"Next {game.get_day_str(i)}", (game.days_played - game.week_day + i, i)))
            
            if game.week_day > 1:
                for i in range(starting_day, game.week_day):
                    if game.calendar.get_future_season(game.days_played - game.week_day + i + 7) in fixed_season:
                        other_week_days.append((f"Next {game.get_day_str(i)}", (game.days_played - game.week_day + i + 7, i)))
        else:
            if game.week_day + 2 <= 7:
                for i in range(game.week_day + 2, 8):
                    other_week_days.append((f"Next {game.get_day_str(i)}", (game.days_played - game.week_day + i, i)))
            if game.week_day > 1:
                for i in range(starting_day, game.week_day):
                    other_week_days.append((f"Next {game.get_day_str(i)}", (game.days_played - game.week_day + i + 7, i)))
    return other_week_days

label select_date_time_dump(fixed_hour=None, fixed_season=None, add_cancel=True):
    if fixed_hour and fixed_hour not in [14, 20]:
        $ renpy.error("fixed_hour must be 14 or 20")
    if fixed_season:
        if isinstance(fixed_season, basestring):
            $ fixed_season = [fixed_season]
        if not set(fixed_season) & {"spring", "summer", "fall", "winter"}:
            $ renpy.error("fixed_season must be spring, summer, fall or winter")

    $ choices = []
    call hour_selection (fixed_hour)
    $ selected_hour = _return
    if selected_hour:
        $ choices.append(selected_hour)
    call tomorrow_selection (fixed_season)
    $ (tomorrow, start) = _return
    if tomorrow:
        $ choices.append(tomorrow)

    call end_of_week_selection (start, fixed_season)
    $ choices.extend(_return)
    if add_cancel:
        $ choices.append(("Cancel", ("cancel", None)))

    $ (day, week_day) = renpy.display_menu(choices)

    if day == "cancel":
        $ day = "cancel"
        $ hour = None
        $ s = None
    elif day != "now":
        if fixed_hour:
            if not game.days_played == day or (game.days_played == day and game.hour < fixed_hour):
                $ hour = fixed_hour
        else:
            if not game.days_played == day or (game.days_played == day and game.hour < 14):
                $ choices = [("Afternoon", 14), ("Evening", 20)]
                $ hour = renpy.display_menu(choices)
            else:
                $ hour = 20

        $ s = "Let's meet up "
        if day == game.days_played and hour == 20:
            $ s += "tonight."
        elif day == game.days_played and hour == 14:
            $ s += "this afternoon."
        elif day == game.days_played + 1 and hour == 20:
            $ s += "tomorrow night."
        elif day == game.days_played + 1 and hour == 14:
            $ s += "tomorrow afternoon."
        elif hour == 20:
            $ s += f"{game.get_day_str(week_day)} evening."
        elif hour == 14:
            $ s += f"{game.get_day_str(week_day)} afternoon."
    else:
        $ day = "now"
        $ hour = game.hour
        $ s = "Let's meet up now"
    return (day, hour, s)

label ask_out_dump:
# game\ev\romance
    if not proactively_asking_4_date:
        return
    if renpy.has_label(f"{active_girl.id}_ask_out"):
        call expression f"{active_girl.id}_ask_out"
    else:
        call expression f"{active_girl.id}_greet"
        $ renpy.show(active_girl.id)
        python:
            choices = []
            if game.hour < 20:
                if not hero.calendar.has_appointment(game.days_played, 14, active_girl.id) and not hero.calendar.has_appointment(game.days_played, 20, active_girl.id) and not game.active_date:
                    choices.append(("this", game.days_played))

            for i in range(1, 7):
                day = game.week_day + i
                if day > 7:
                    day -= 7
                if not hero.calendar.has_appointment(game.days_played + i, 14, active_girl.id) and not hero.calendar.has_appointment(game.days_played + i, 20, active_girl.id):
                    if i == 1:
                        choices.append(("tomorrow", game.days_played + i))
                    else:
                        choices.append((f"next {game.get_day_str(day)}", game.days_played + i))

            str_day, day = randchoice(choices)
            if game.hour < 14 :
                choices = [("afternoon", 14), ("evening", 20)]
                str_hour, hour = randchoice(choices)
            else:
                str_hour, hour = ("evening", 20)
        active_girl.say "Would you like to go somewhere with me [str_day] [str_hour]?"
        $ choices = [("Yes", 1), ("No", 2)]
        if renpy.display_menu(choices) == 1:
            call expression f"ask_out_dialogues_1_{hero.gender}"
            $ hero.calendar.add(day, DateAppointment(hour, active_girl.id))
            $ active_girl.love += 1
        else:
            call expression f"ask_out_dialogues_2_{hero.gender}"
            $ active_girl.love -= 1
        $ renpy.hide(active_girl.id)
    return

label check_condom_usage_dump(f_npc, love=160, drinks=1, sub=None):
    $ CONDOM = False
    if not (f_npc.flags.pregnant or f_npc.flags.pill or f_npc.flags.pregrequest):
        menu:
            "Use protection" if hero.has_condom():
                $ CONDOM = hero.use_condom()
                if renpy.has_label(f"{f_npc.id}_use_condom"):
                    call expression f"{f_npc.id}_use_condom"
                    if _return in ["leave_without_gain", "leave_with_gain"]:
                        return False
                    elif _return == False:
                        $ CONDOM = False
                else:
                    "I grab a condom from the bedside table before going any further."
            "Don't use protection":
                if renpy.has_label(f"{f_npc.id}_intro_condom"):
                    call expression f"{f_npc.id}_intro_condom"
                if f_npc.force_condom_use(love=love, drinks=drinks, sub=sub):
                    if sub and renpy.has_label(f"{f_npc.id}_sub_warn_condom"):
                        call expression f"{f_npc.id}_warn_condom"
                    elif renpy.has_label(f"{f_npc.id}_warn_condom"):
                        call expression f"{f_npc.id}_warn_condom"
                    else:
                        $ renpy.say(f_npc.id, "Aren't you forgetting a little something?")
                    if sub and f_npc.sub < sub:
                        if renpy.has_label(f"{f_npc.id}_sub_condom_menu"):
                            call expression f"{f_npc.id}_sub_condom_menu"
                            return _return
                        else:
                            mike.say "You're going to take my cock raw and you're going to like it!"
                    elif f_npc.love >= love - int(love * .15):

                        if renpy.has_label(f"{f_npc.id}_force_condom"):
                            call expression f"{f_npc.id}_force_condom"
                            if _return == False:
                                $ f_npc.love -= 10
                                return False
                            $ CONDOM = True
                        else:
                            "I grab a condom."
                            $ CONDOM = hero.use_condom()
                    else:
                        scene expression f"bg {game.room}"
                        $ renpy.show(f"{f_npc.id} angry naked")
                        show fx anger
                        if renpy.has_label(f"{f_npc.id}_mad_condom"):
                            call expression f"{f_npc.id}_mad_condom"
                        else:
                            $ renpy.say(f_npc.id, "No condom, no sex.")
                        $ f_npc.love -= 10
                        return False
                else:
                    if f_npc.pregnant and renpy.has_label(f"{f_npc.id}_pregnant_condom"):
                        call expression f"{f_npc.id}_pregnant_condom"
                    elif f_npc.flags.pill and renpy.has_label(f"{f_npc.id}_pill_condom"):
                        call expression f"{f_npc.id}_pill_condom"
                    elif f_npc.flags.drugs and renpy.has_label(f"{f_npc.id}_drugs_condom"):
                        call expression f"{f_npc.id}_drugs_condom"
                    elif renpy.has_label(f"{f_npc.id}_no_condom"):
                        call expression f"{f_npc.id}_no_condom"
    return True

label npc_bye_outfit_dump(npc, bye_outfit=None):
# game\cl\labels_person
    $ renpy.dynamic("npc_outfit", "bye_day", "bye_hour", "h", "activity")
    if bye_outfit:
        $ npc_outfit = bye_outfit
    else:
        $ npc_outfit = npc.get_clothes()
    $ bye_day = game.week_day
    $ bye_hour = game.hour
    if bye_hour > 23:
        $ bye_hour = 0
        $ bye_day = bye_day + 1
        if bye_day > 7:
            $ bye_day = 1
    $ (h, activity) = npc.get_activity(bye_hour)
    return bye_day, h, activity, npc_outfit

screen shopping(items=[], clerk=None):
# game\cl\labels_ui
    style_prefix "shopping"
    variant "modded_screen"
    modal True
    key ["K_ESCAPE", "mouseup_3", "pad_b_press"] action Return("exit")
    button pos (0, 0) xysize (1280, 720) action Return("exit")
    on "show" action [Hide("quick_menu"), Hide("say")]
    # use overlay_ui
    if clerk:
        if persistent.new_ui:
            add clerk align (0.7, 1.0)
        else:
            add clerk align (0.25, 1.0)
    vbox:
        if persistent.new_ui:
            xalign 0.2
        else:
            xalign 0.75
        ypos 100
        spacing 10
        xsize 315
        frame:
            ysize 435
            background "gui/inv/inventory_box.png"
            label Room.find(game.room).display_name alt ""
            viewport id "inventory_vp":
                style_prefix "shopping_items"
                xfill True
                pos (10, 55)
                ysize 352
                draggable True
                mousewheel True
                has vbox
                for i, (item_name, item_id, item_price, item_tooltip) in enumerate(sorted(items, key=lambda x: x[0])):
                    hbox:
                        xsize 0.93
                        button sensitive item_price <= hero.money action Return((item_id, item_price)) default_focus (1 if i == 0 and check_controller() else 0):
                            xfill True
                            text text_tag_resize(item_name, 270) alt ""
                            hbox:
                                xalign 1.0
                                text "[item_price] " alt ""
                                add hero.money.icon yalign 0.5
                            tooltip ItemBase.find(item_id)
                            alt f"{item_name}. money cost: {item_price}. " + replace_tags_alt(" ".join(item_tooltip))
            vbar value YScrollValue("inventory_vp") left_bar "gui/inv/vertical_idle_bar.png" thumb "gui/inv/vertical_idle_thumb.png" right_bar "gui/inv/vertical_idle_bar.png" xmaximum 11 ymaximum 370 xalign 1.0 ypos 50 unscrollable "hide" alt "scroll "
        fixed:
            ysize 29
            imagebutton auto "gui/button_%s.png" action Return("exit") alt "Exit"
            text "Exit" color "#ffffff" font "palanquin_bold" xalign 0.5 alt ""
 #   $ tooltip = GetTooltip() godoftheearth
 #   if tooltip:
 #      nearrect:
 #          focus "tooltip"
 #          style_prefix "tooltips"
 #          has frame
 #          yanchor 0
 #          xalign 0.5
 #          xpadding 20
 #          text tooltip substitute False yalign 0.05
    if persistent.new_ui:
        use tooltip
    else:
        use tooltip_old_ui
#    $ tooltip_data = GetTooltip() Thinman, angela1122 and AI
#     if tooltip_data:
#         if persistent.new_ui:
#             use tooltip
#         else:
#             use tooltip_old_ui

screen choose_gift(exc=None):
    style_prefix "inventory"
    variant "modded_screen"
    key ["K_ESCAPE", "mouseup_3", "pad_b_press"] action Return("exit")
    button pos (0, 0) xsize 1280 ysize 720 action Return("exit")
    on "show" action [Hide("quick_menu"), Hide("say")]
    # if active_girl.id:
    #    add "[active_girl.id]" xalign 0.25 yalign 1.0
    vbox:
        if persistent.new_ui:
            xalign 0.2
        else:
            xalign 0.75
        ypos 100
        spacing 10
        xsize 315
        frame:
            ysize 88
            background "gui/inv/equipment_box.png"
            vbox spacing -15:
                label "Clothes:" text_size 25 alt ""
                label "Accessory:" text_size 25 alt ""
            vbox spacing 6:
                pos (145, 10)
                $ clothes, accessory = hero.equipment_for_ui
                text "[clothes]"# alt ""
                text "[accessory]"# alt ""
        frame:
            ysize 435
            background "gui/inv/inventory_box.png"
            label "Gift" alt ""
            if hero.inventory:
                viewport id "inventory_vp":
                    style_prefix "inventory_items"
                    xfill True
                    pos (10, 55)
                    ysize 352
                    draggable True
                    mousewheel True
                    has vbox
                    for item in Gift.filtered_sort(
                            filter=lambda x: x.name in hero.inventory,
                            key=lambda x: x.display_name,
                        ):
                        $ t = item.display_name
                        $ n = hero.has_item(item.name)
                        if n > 1:
                            $ t += " ({})".format(n)
                        # $ tmp = item.get_tooltip() + [x for x in item.bonus_traits if x.replace("not_", "") in active_girl.traits] + [x for x in active_girl.desire_factors if x.replace("not_", "") in item.tags or x.replace("not_", "") == item.name]
                        # if active_girl.flags["gift" + item.name]:
                        #    $ tmp += [f"Times:{active_girl.flags['gift' + item.name]}"]
                        $ insensitive_tooltip = ""

                        hbox:
                            xsize 0.93
                            button action Return(item):
                                xfill True
                                yfill True#
                                yalign 0.5
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    text text_tag_resize(t, (275 if discard_mode else 295), style.inventory_items_text.size):
                                        align (0.0, 0.5) # text t yalign 0.5
                                        alt t + ". " + replace_tags_alt(" ".join(item.get_tooltip(True)))
                                    text item.icon align (1.0, 0.5) style "inventory_items_text_icon" alt ""
                                tooltip item # tooltip tmp # tooltip item.get_tooltip()

                            $ insensitive_tooltip += "{color=#ddddddcc}A gift for someone{/color}"
                            button:
                                style "invisible_button"
                                action NullAction()
                                xfill True
                                yfill True
                                yalign 0.5
                                tooltip insensitive_tooltip
                                keyboard_focus False
                                alt t + " not usable now. " + replace_tags_alt(" ".join(insensitive_tooltip))

                vbar value YScrollValue("inventory_vp") left_bar "gui/inv/vertical_idle_bar.png" thumb "gui/inv/vertical_idle_thumb.png" right_bar "gui/inv/vertical_idle_bar.png" xmaximum 11 ymaximum 370 xalign 1.0 ypos 50 unscrollable "hide" alt "scroll "

        fixed:
            xysize (315, 29)
            imagebutton auto "gui/button_%s.png" action Return("exit")
            text "Exit" color "#ffffff" font "palanquin_bold" xalign 0.5
    # if GetTooltip(): godoftheearth
    #     hbox:
    #         xalign 0.5
    #         ypos 615
    #         text "{b}{/b} ".join(GetTooltip()) color "#FFFFFF"
    if persistent.new_ui:
        use tooltip
    else:
        use tooltip_old_ui
#    $ tooltip_data = GetTooltip() Thinman, angela1122 and AI
#     if tooltip_data:
#         hbox:
#             xalign 0.5
#             ypos 615
#             if isinstance(tooltip_data, (list, tuple)):
#                 text "{b}{/b} ".join(str(x) for x in tooltip_data) color "#FFFFFF"
#             else:
#                 text str(tooltip_data) color "#FFFFFF"

screen say(who, what, person=None):
# screen
    zorder 2
    style_prefix "say"
    variant "modded_screen"

    frame:
        xsize 800
        ysize 144
        yanchor "bottom"
        ypos 700
        xalign 0.5

        background Transform(im.Scale("gui/textbox.png", 800, 144), alpha=persistent.window_opacity)

        if who:
            window:
                style "namebox"
                pos -30, -30
                $ Who = who.upper()
                hbox:
                    yalign 0.5
                    spacing 10
                    hbox:
                        xminimum 168
                        text Who xpos 5 yalign 0.5 font "palanquin_bold" size 25 color "#006284"
                    if isinstance(person, Person):
                        add f"sayicon {person.id}" yalign 0.5
                    elif isinstance(person, Hero):
                        if hero.is_female:
                            add "sayicon bree" yalign 0.5
                        else:
                            add "sayicon mike" yalign 0.5
                    elif renpy.exists(f"gui/action_icons/button_{who}.png"):
                        add f"gui/action_icons/button_{who}.png" xysize (40, 40) yalign 0.5

        frame:
            style "invisible_frame"
            xsize 780
            ysize 120
            xpos 10
            ypos 15
            text what font "exo2_regular" size 23 color "#ffffff" id "what" align 0.0,0.0

    add SideImage() xalign 0.0 yalign 1.0

label sleep_dump(sleep_girl=None, sleep_room=hero.bedroom):
# game\ac\sleep
    $ game.room = sleep_room
    python:

        duration = 8
        energy_recovery = 1.0
        if hero.has_skill("no_sleep"):
            duration -= 2
            energy_recovery += 0.25
        if "luxury_bed" in hero.inventory:
            energy_recovery += 0.25

        wake_up_event = None
        alarm_triggered = False
        is_hungry = False
        fully_rested = False

        energy_gained = 0.0
        hunger_decay = 0.0
        grooming_decay = 0.0

        for slept_hours in range(1, duration + 1):
            
            game.pass_time()
            energy_gained += energy_recovery
            hunger_decay += 0.4 if hero.has_skill("iron_stomach") else 0.5
            grooming_decay += 0.3
            
            if sleep_room == hero.bedroom:
                
                for event in WakeUpEvent.valid_events():
                    wake_up_event = event
                    break 
                if wake_up_event is not None:
                    break 
                
                if game.flags.alarm_clock and game.flags.alarm_time == game.hour:
                    alarm_triggered = True
                    break
            
            if hero.hunger <= hunger_decay:
                is_hungry = True
                break

        if slept_hours == duration or fully_rested:
            energy_gained += 1.0
            hero.fun += 1

        hero.energy += energy_gained
        hero.hunger -= hunger_decay
        hero.grooming -= grooming_decay

        if slept_hours >= 4 and sleep_room == hero.bedroom:
            if "fitness_machine" in hero.inventory:
                if randint(1, 3) == 3:
                    hero.fitness += 1
            if "knowledge_machine" in hero.inventory:
                if randint(1, 3) == 3:
                    hero.knowledge += 1
            if "charm_machine" in hero.inventory:
                if randint(1, 3) == 3:
                    hero.charm += 1

    scene expression f"bg {game.room}" at blur(16), dark with dissolve
    if not sleep_girl:
        show chibi sleep with dissolve
    else:
        if isinstance(sleep_girl, list):
            $ hero.flags.slept_with = TemporaryFlag(sleep_girl, "day")
            show expression "multisleep homeharem {}".format(" ".join(sleep_girl))
        else:
            $ hero.flags.slept_with = TemporaryFlag([sleep_girl], "day")
            show expression "cuddle {}".format(sleep_girl)

    "Zzz...{w=1}{nw}"

    if wake_up_event is not None:
        call event_do (wake_up_event)
    else:
        scene expression "bg {}".format(game.room)
        with dissolve
        if alarm_triggered:
            if not persistent.mute_alarm_clock:
                play sound alarm_clock
            "The alarm clock rings"
        elif fully_rested:
            "I'm feeling fully rested."
    return

label haircut_dump:
# game\bg\mall1\mall1
    show chibi haircut
    if hero.is_female and hero.morality <= -50:
        if hero.flags.first_dye:
            menu:
                "Dye my hair in pink" if not hero.flags.haircut:
                    "I get my hair cut and dyed."
                    $ hero.flags.haircut = True
                "Use my natural color" if hero.flags.haircut:
                    "I like my natural color."
                    $ hero.flags.haircut = False
                "Just a little hair care":
                    "I just need to cut the tips."
        else:
            "I need change. I will dye my hair."
            $ hero.flags.haircut = True
            $ hero.flags.first_dye = True
    else:
        "I get my hair cut."
        $ hero.money += 50
    "..."
    if hero.charm < 50:
        "I already feel better like this."
        $ hero.charm += 3
    elif hero.charm < 75:
        "It slightly better but nothing life changer."
        $ hero.charm += 1
    else:
        "I don't think a little haircut would change much in the charisma I give off though..."
    return

label bree_about_kiss_dump:
    show bree
    "[bree.name] walks toward me."
    call bree_greet
    show bree talkative blush
    bree.say "About that kiss..."
    show bree flirt -blush
    mike.say "Yes?"
    show bree talkative blush
    bree.say "Could you forget about it?"
    bree.say "I don't want it to be awkward between us..."
    show bree flirt -blush
    $ result = renpy.display_menu([("Yes", 1), ("No", 2)])
    if result == 1:
        mike.say "Sure, It's already forgotten."
        show bree smile
        bree.say "Thanks."
        $ bree.love += 1
    else:
        if hero.charm >= 20:
            mike.say "I don't want to, it's too sweet a memory..."
            show bree smile blush
            bree.say "Well, try anyway... Please."
            $ bree.love += 2
        else:
            mike.say "No can do, I am still rock hard thinking about it!"
            show bree annoyed
            bree.say "Jerk!"
            $ bree.love -= 3
    hide bree
    return

label tickle_dump:
    call expression f"{active_girl.id}_greet"
    $ renpy.show(active_girl.id)
    if renpy.has_label(f"{active_girl.id}_tickle_activity"):
        call expression f"{active_girl.id}_tickle_activity"
    else:
        "I tickle [active_girl.name]."
        $ gain = 0
        if active_girl.traits is not None:
            if "playful" in active_girl.traits:
                $ gain += 1
            elif "not_playful" in active_girl.traits:
                $ gain -= 1
            if "dominant" in active_girl.traits:
                $ gain -= 1
            if "princess" in active_girl.traits:
                $ gain -= 1
        $ active_girl.love += gain
    if hero.is_female and hero.morality >= 50:
        $ hero.morality -= 1
    $ renpy.hide(active_girl.id)
    return
