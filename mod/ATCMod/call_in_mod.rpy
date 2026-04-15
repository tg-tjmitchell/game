init python:
    Activity(**{
        "name": "call_in_mod",
        "display_name": "Call someone in (mod)",
        "label": "callinmod",
        "duration": 0,
        "icon": "knock",
        })

label callinmod:
    call screen callinmod
    return

screen callinmod:

    frame style "cheats_frame":
        xalign 0.5
        yalign 0.3
        xsize 300
        ysize 470
        xpadding 20
        ypadding 20
        has vbox
        viewport id "callmod":
            draggable True
            mousewheel True
            transclude
            vbox:
                # $ import re
                for person in Person.sort(key=lambda x: x.id):
                    $ notIn=True
                    # elif str(game.room) == "kitchen" and str(person.id) == "Aletta":
                    #    $ notIn=False
                    if str(hero.gender) == "female" and str(person.id) == "bree": # str(game.room) == "amusmentpark" and Info :  Forced: only male
                        $ notIn=False
                    elif str(hero.gender) == "male" and str(person.id) == "danny": # Exception: .
                        $ notIn=False
                    elif str(person.id) == "dylan": # Exception: Imagebutton does not have a idle image. (auto='button_dylan %s').
                        $ notIn=False
                    elif str(hero.gender) == "male" and str(person.id) == "dwayne":
                        $ notIn=False
                    elif str(hero.gender) == "male" and str(person.id) == "mike": # Info :  Forced: only female
                        $ notIn=False
                    elif str(hero.gender) == "male" and str(person.id) == "master":
                        $ notIn=False
                    elif str(hero.gender) == "male" and str(person.id) == "ryan":
                        $ notIn=False
                    elif str(hero.gender) == "male" and str(person.id) == "shawn": # str(game.room) == "beach" and
                        $ notIn=False
                    elif str(hero.gender) == "male" and str(person.id) == "victor":
                        $ notIn=False
                    elif str(person.id) == "violaine":
                        $ notIn=False
                    # $ Anonymous50000_output.debugPrint("Forced: " + str(person) + " - " + str(person.id)) # object - name
                    if (notIn):
                        textbutton person.name action [Call("cheat_callin", person.id), Return()] style "cheats_button"
        vbar value YScrollValue("callmod") xpos 20
        textbutton "Close" action [Return()] style "cheats_button" text_xalign 0.5 text_yalign 0.63 ypos 20

init -10 python:
    def cheat_callinme(owner):
        reona.flags.confronted_cheat = True

label cheat_callin(owner):
    $ tgt = cheat_find_target(owner)
    # Anonymous50000_output.debugPrint("Forced: " + str(tgt) + " - " + str(owner)) # object - name
    $ tgt.flags.forceLocation = (game.days_played, game.hour, game.room)
    if tgt.activity_name == "sleep": # tgt == "angela" or tgt == "cherie":
        "Boogeyman" "{color=#f00} WARNING !!{/color}\n{color=#000000}Are you sure you want to wake up the girl?{/color}"
        $ result = renpy.display_menu([("Yes, Hey! You awake?", 1), ("No, i'd rather not wake her.", 2)])
        if result == 1:
            "You want some hot joe?"
            "No thanks - I don't need caffeine to keep me awake!"
            # tgt.activity_name = "shopping"
            $ interact_girl.object = tgt
            scene expression f"bg {game.room}"
            $ _return = interact_girl
            $ active_girl.object = interact_girl
            $ hero.activity = Activity.find("interact")
            $ cache_date_girl = date_girl.object
            $ cache_active_girl = active_girl.object
            $ cache_smartphone_girl = smartphone_girl.object
            $ event_triggered = False
            $ renpy.dynamic("valid_events")
            $ valid_events = InteractEvent.valid_events()
            while valid_events:
                $ event = valid_events.pop(0)
                $ event_triggered = True
                call event_do (event)
                if (date_girl.object and date_girl.object != cache_date_girl) or (active_girl.object and active_girl.object != cache_active_girl) or (smartphone_girl.object and smartphone_girl.object != cache_smartphone_girl) or (event.quit):
                    $ valid_events = []
            if event_triggered:
                $ active_girl.object = None
                $ hero.activity = None
                $ renpy.hide(interact_girl.id)
                return
            else:
                while True:
                    $ active_girl.object = interact_girl
                    $ bye_outfit = interact_girl.get_clothes()
                    scene expression f"bg {game.room}"
                    $ renpy.show(interact_girl.id)
                    call screen nointeractstop(interact_girl)
                    # if action call screen interact(interact_girl)
                    if isinstance(_return, BaseActivity):
                        call activity_do (_return)
                        if _return == "end_event":
                            $ active_girl.object = None
                            $ hero.activity = None
                            $ renpy.hide(interact_girl.id)
                            return
                    else:
                        $ active_girl.object = None
                        $ hero.activity = None
                        $ renpy.hide(interact_girl.id)
                        return
                    if interact_girl.room != game.room:
                        $ active_girl.object = None
                        $ hero.activity = None
                        $ renpy.hide(interact_girl.id)
                        return
                    if not Room.find(game.room).test():
                        $ active_girl.object = None
                        $ hero.activity = None
                        $ renpy.hide(interact_girl.id)
                        return
                    if bool(game.active_date) and game.hour in (0, 18, 24, 4):
                        $ active_girl.object = None
                        $ hero.activity = None
                        $ renpy.hide(interact_girl.id)
                        return
            return
        if result == 2:
            "Leave me alone, I was asleep..."
            return
    return

# screen interact(interact_girl):
#     default helper = False
#     use npc_info(interact_girl, True)
#     $ activities = [(valid_activity, valid_activity.icon, valid_activity.display_name) for valid_activity in InteractActivity.valid_activities()]
#     use actions(activities, helper)
#     if persistent.new_ui:
#         use tooltip
#     else:
#         use tooltip_old_ui

screen nointeractstop(interact_girl):
# game\cl\labels_ui
# screen choose_talk(subjects)
    default helper = False
    # if helper:
    #    $ helper_position, helper_name, helper_type = helper
    use npc_info(interact_girl, True) # use girl_info(interact_girl, True)
    $ activities = list((act, act.icon, act.display_name) for act in InteractActivity.valid_activities())
    $ activities.append(("cancel", "cancel", "Cancel"))
    frame:
        style "invisible_frame"
        add "gui/actions_box.png" xalign 0.5 ypos 585
        ypos -15
        xsize 778
        xalign 0.5
        vbox:
            xfill True
            ypos 620
            yanchor 1.0
            hbox:
                xalign 0.5
                if helper and helper_type == "room":
                    text "Go to [helper_name]" size 23 font "exo2_regular" color "#FFFFFF" outlines [(1, "#0099ff", 0, 0)] xalign 0.5
                elif helper and helper_type == "activity":
                    text helper_name size 23 font "exo2_regular" color "#FFFFFF" outlines [(1, "#0099ff", 0, 0)] xalign 0.5
            hbox:
                xalign 0.5
                spacing 30
                text "No action avaiable" size 23 font "exo2_regular" color "#FFFFFF" outlines [(1, "#0099ff", 0, 0)] xalign 0.5
                imagebutton:
                    auto f"button_cancel %s"
                    hovered SetScreenVariable("helper", ((640,625), "Cancel", "activity"))
                    unhovered SetScreenVariable("helper", False)
                    action Return("cancel")
                    if isinstance("cancel", BaseActivity):
                        tooltip cancel.get_tooltip()
                    alt "Cancel"
    if GetTooltip():
        hbox:
            xalign 0.5
            ypos 615
            text " ".join(GetTooltip()) color "#FFFFFF"

label quo_vadis:
# Info :  Forced: Aletta
# Info :  Forced: Alexis
# Info :  Forced: Amy
# Info :  Forced: Angela
# Info :  Forced: Anna
# Info :  Forced: Audrey
# Info :  Forced: Ayesha
# Info :  Forced: Bree
# Info :  Forced: Camila
# Info :  Forced: Cassidy
# Info :  Forced: Cherie
# Info :  Forced: Danny
# Info :  Forced: Dwayne
# Info :  Forced: Emma
# Info :  Forced: Hanna
# Info :  Forced: Harmony
# Info :  Forced: Jack
# Info :  Forced: Kat
# Info :  Forced: Kleio
# Info :  Forced: Kylie
# Info :  Forced: Lavish
# Info :  Forced: Lexi
# Info :  Forced: Master
# Info :  Forced: Mike
# Info :  Forced: Minami
# Info :  Forced: Morgan
# Info :  Forced: Palla
# Info :  Forced: Reona
# Info :  Forced: Ryan
# Info :  Forced: Samantha
# Info :  Forced: Sasha
# Info :  Forced: Scottie
# Info :  Forced: Shawn
# Info :  Forced: Shiori
# Info :  Forced: Victor
    if girl.id == "Master":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the beach. Try change the room!")
    elif str(game.room) == "amusmentpark": # "amusement"
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the amusement park.")
    elif str(game.room) == "apartmentbuilding": # "house": # "housemap" # "mansion"
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at home. Guess the room!")
    elif str(game.room) == "bedroom1":
        $ Anonymous50000_output.debugPrint(str(person.id) + "In my bed sleeping, where do you want me to be?")
    elif str(game.room) == "bedroom2":
        $ Anonymous50000_output.debugPrint(str(person.id) + "In my bed sleeping, where do you want me to be?")
    elif str(game.room) == "bedroom3":
        $ Anonymous50000_output.debugPrint(str(person.id) + "In my bed sleeping, where do you want me to be?")
    elif str(game.room) == "bedroom4":
        $ Anonymous50000_output.debugPrint(str(person.id) + "In my bed sleeping, where do you want me to be?")
    elif str(game.room) == "bedroom5":
        $ Anonymous50000_output.debugPrint(str(person.id) + "In my bed sleeping, where do you want me to be?")
    elif str(game.room) == "bedroom6":
        $ Anonymous50000_output.debugPrint(str(person.id) + "In my bed sleeping, where do you want me to be?")
    elif str(game.room) == "bathroom":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at home. Guess the room!")
    elif str(game.room) == "kitchen":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at home. Guess the room!")
    elif str(game.room) == "pool":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at home. Guess the room!")
    elif str(game.room) == "rooftop":
        $ Anonymous50000_output.debugPrint(str(person.id) + "In front of your house.")
    elif str(game.room) == "firstfloorbathroom":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at home. Guess the room!")
    elif str(game.room) == "livingroom":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at home. Guess the room!")
    elif str(game.room) == "secondfloor":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at home. Guess the room!")
    elif str(game.room) == "attic":
        $ Anonymous50000_output.debugPrint(str(person.id) + "Looking at you from the window...")
    elif str(game.room) == "alley":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am in the city. Guess the room!")
    elif str(game.room) == "street":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am in the city. Guess the room!")
    elif str(game.room) == "map":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am in the city. Guess the room!")
    elif str(game.room) == "golf":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "photostudio":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "shootingrange":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "trailer":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "zoo":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "bookstore":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "bakery":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "clothesshop":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "arcade":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "flowershop":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "mall1":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "publicpool":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "jewelrystore":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "mall2":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "tattooshop":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "electronic":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "drugstore":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "coffeeshop":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the mall. Guess the room!")
    elif str(game.room) == "beach":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the beach.")
    elif str(game.room) == "waterpark":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the waterpark.")
    elif str(game.room) == "cinema":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the cinema.")
    elif str(game.room) == "familyrestaurant": # "restaurant":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the restaurant.")
    elif str(game.room) == "hospital": # "hospitalroom":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the hospital.")
    elif str(game.room) == "gym": # "mma":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the gym.")
    elif str(game.room) == "lounge":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the lounge.")
    elif str(game.room) == "office":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at work. Guess the room!")
    elif str(game.room) == "personal":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at work. Guess the room!")
    elif str(game.room) == "breakroom":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at work. Guess the room!")
    elif str(game.room) == "alettaoffice":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at work. Guess the room!")
    elif str(game.room) == "ceo":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at work. Guess the room!")
    elif str(game.room) == "onsen":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am on a little trip.")
    elif str(game.room) == "park":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the park.")
    elif str(game.room) == "station":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the train station.")
    elif str(game.room) == "stripclub":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the strip club.")
    elif str(game.room) == "sexshop":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the sex shop.")
    elif str(game.room) == "university":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the university. Guess the room!")
    elif str(game.room) == "classroom":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the university. Guess the room!")
    elif str(game.room) == "library":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the university. Guess the room!")
    elif str(game.room) == "pub":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the pub.")
    elif str(game.room) == "nightclub":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the nightclub. Guess the room!")
    elif str(game.room) == "vip":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the nightclub. Guess the room!")
    elif str(game.room) == "church":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the church.")
    elif str(game.room) == "punkbar":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the punk bar downtown.")
    elif str(game.room) == "policestation": # "jail":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the police station.")
    elif str(game.room) == "kart":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the kart track.")
    elif str(game.room) == "studio":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am practicing the studio.")
    elif str(game.room) == "maidcafe":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the maid cafe.")
    elif str(game.room) == "garage":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the garage.")
    elif str(game.room) == "forest":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am in the forest.")
    elif str(game.room) == "cemetery":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the cemetery.")
    elif str(game.room) == "aquarium":
        $ Anonymous50000_output.debugPrint(str(person.id) + "say I am at the aquarium.")
#       call screen answer_question
#       "The answer was [answer]"
    return #       jump teleport
