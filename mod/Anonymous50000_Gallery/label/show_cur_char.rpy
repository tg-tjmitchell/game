init -15 python:
#   game cl class_person.rpy
#   init -16 python: #     class Person(ParentRegistry, Countered, Flagged):
        def get_clothes_mod(self, clothes=None):
            if not clothes:
####added
                if not self.flags.commandOutfit_overrides:
                    self.flags.commandOutfit_overrides = {}
                # Anonymous50000_output.debugPrint(self.flags.commandOutfit)
                if self.flags.commandOutfit:
                    if isinstance(self.flags.commandOutfit, str): 
                        if "date" in self.flags.commandOutfit:
                            if "sexy" not in self.flags.commandOutfit and "sexydate" not in self.flags.commandOutfit_overrides:
                                self.flags.commandOutfit_overrides["sexydate"] = self.flags.sexydate
                                self.flags.sexydate = False
                            if "slutty" not in self.flags.commandOutfit and "sluttydate" not in self.flags.commandOutfit_overrides:
                                self.flags.commandOutfit_overrides["sluttydate"] = self.flags.sluttydate
                                self.flags.sluttydate = False
                        elif "swim" in self.flags.commandOutfit:
                            if "sexy" not in self.flags.commandOutfit and "sexyswimsuit" not in self.flags.commandOutfit_overrides:
                                self.flags.commandOutfit_overrides["sexyswimsuit"] = self.flags.sexyswimsuit
                                self.flags.sexyswimsuit = False
                    clothes = self.flags.commandOutfit
                else:
                    if len(self.flags.commandOutfit_overrides) > 0:
                        for outfit_key, outfit_value in self.flags.commandOutfit_overrides.items():
                            self.flags[outfit_key] = outfit_value
                        self.flags.commandOutfit_overrides = {}
####added end
                    if game.active_date.on_date(self.id):
                        if game.active_date.clothes:
                            clothes = game.active_date.clothes
                        else:
                            clothes = "casual"
                    elif (
                    self.room
                    and game.room
                    and self.room == game.room
                    and self.activity.get("room", None) == game.room
                    and self.activity.get("clothes", None)
            ):
                        clothes = self.activity["clothes"]
                    elif game.room and Room.find(game.room).outfit:
                        clothes = Room.find(game.room).outfit
                    else:
                        clothes = "casual"
            return clothes

        def set_room_mod(self, temp_room=None):
####added
            if not self.flags.followme:
                self.flags.followme = False
            if self.flags.followme and not self.flags.hidden:
                self.flags.forceLocation = (game.days_played, game.hour, game.room)
                self.set_activity()
                temp_room = self.activity.get("room", "none")
####added end
            if self.flags.forceLocation == (game.days_played, game.hour, self.room):
                return
            elif temp_room is None:
                self.set_activity()
                temp_room = self.activity.get("room", "none")
            if (
            self.room != temp_room
            and self.room is not None
            and Room.find(self.room) is not None
        ):
                try:
                    Room.find(self.room).present_girls.remove(self)
                except ValueError:
                    pass
            self.room = temp_room
            if (
            Room.find(self.room) is not None
            and self not in Room.find(self.room).present_girls
        ):
                Room.find(self.room).present_girls.append(self)

        def get_activity_mod(self, hour="Now"):
            if hour != "Now":
                if hour > 23:
                    hour = 0
                    day = game.calendar.day_of_week + 1
                    if day > 7:
                        day = 1
                else:
                    day = game.calendar.day_of_week
            else:
                hour = game.hour
                day = game.calendar.day_of_week
            day = str(day)
            schedule = self.get_schedule()
            for k in schedule.keys():
                if day in k:
                    break
            hours = sorted([int(a) for a in schedule[k].keys()])
            for a in hours:
                if hour <= a:
                    break
            a = str(a)
            if game.active_date.on_date(self.id):
                if game.active_date.clothes:
                    result = {
                    "activity": "date",
                    "clothes": game.active_date.clothes,
                    "room": game.room,
                }
                else:
                    result = {"activity": "date", "clothes": "casual", "room": game.room}
            else:
                if (
                not self.flags[f"activity-{day}-{a}"]
                or self.flags[f"activity-{day}-{a}"].get("activity") == "date"
            ):
                    r = self.flags[k + a]
                    if r:
                        result = r
                    else:
                        tmp_list = []
                        for c in schedule[k][a]:
                            if (
                            "seasons" in c.keys()
                            and str(game.season) not in c["seasons"]
                        ):
                                continue
                            if "conditions" in c.keys():
                                tmp_cond_list = all(
                                [safe_eval(cond) for cond in c["conditions"]]
                            )
                                if not tmp_cond_list:
                                    continue
                            tmp_list.append(c)
                        if tmp_list:
                            if persistent.schedule_randomness:
                                result = randchoice(tmp_list)
                                self.flags[k + str(a)] = TemporaryFlag(result, 1)
                            else:
                                result = tmp_list[0]
                                self.flags[k + str(a)] = TemporaryFlag(result, 1)
                        else:
                            _, result = self.get_activity(hour=int(a) + 1)
                else:
                    result = self.flags[f"activity-{day}-{a}"]
####added                   
                if self.flags.followme:
                    result["activity"] = "follow"
                    result["room"] = game.room
                    result["clothes"] = room.outfit
####added end
            return a, result

label gallery_anonymous50000_test_show_char:
    call gallery_anonymous50000_setup
    $ renpy.scene(layer="overlay")
    $ renpy.show(Anonymous50000_var.gallery_anonymous50000_test_selected_char, layer="overlay")
    call gallery_anonymous50000_end_replay
    call screen gallery_anonymous50000_test
    return

# Lokplart -> Mar 17, 2024 -> #37,297
# Is anyone by chance interested in a mod that allows you to command a girl to follow you anywhere you go and also command a girl to only wear a specific outfit?
# I'm on my like 6th playthrough and I'm trying to achieve a save file where I've seen and done EVERYTHING and I did this thing for myself.
# It's not tested that much. It can definitely break things if you leave it on all the time (like forcing a girl to have a dress outfit on the beach date will result in her being naked or wearing her swimsuit in some of the activity CGs).
# I don't recommend this on a first playthrough, but if you're on your 2nd or later playthrough and you mostlyknow how the events are supposed to go, you should be fine. It's definitely funny having everyone in their Halloween or wedding outfits :KEK:
# Anyway, I'll leave this here. It's replacing game files so if you have your game unarchived, make sure to backup the originals.
# If you want to uninstall it from a save file after using it, make sure all functionalities are turned off, save, delete the .rpy files you got from me (+ their respective .rpyc files) and you should be good (backup your save just in case :KEK: )
# You have to be able to use the "Command" interaction on a girl.
# The follow command is in the "Can you do something for me" menu.
# The outfit command has it's own menu called "Change into another outfit". Some outfits need to be gifted to appear there, some are just there cause I was too lazy to look up the flags for all the outfits. Anything in the "Misc" and "Extra" menus might have weird CGs on some interactions.
# Also, I've removed the "Once a day" restriction on the command for convenience.
# Do let me know if this breaks anything for you. I'll fix it if it's not too much of a hassle.
# Attachments -> LoSeSb Extended Command Mod.zip -> 9.8 KB -> Reactions: Storm4n, Edward107, Not so well and 2 others 
# Edward107 -> Jul 17, 2025 -> #43,217
# Sorry to interrupt you guys time here some line of command to change the outfit for the girl that i compile from Lokplart code.If you guys want to use the file please refer to page 1865for guidance.Here the updated code.Credit to Lokplart for this amazing mod.
# Attachments -> LoSeSb_Extended_Command_Mod.zip -> 12.6 KB -> Reactions: Tenyasha and Storm4n 
#  game cl class_person.rpy
#        def get_clothes(self, clothes=None):
#        def set_room(self, temp_room=None):
#        def get_activity(self, hour="Now"):
#  game ac command.rpy
# init python:
#    InteractActivity(**{
#        "name": "command",
#        "once_day": "ACTIVE", #  removed

#   ac = BaseActivity.find("command")
#   ac.once_day = False

#                "Follow me" if not active_girl.flags.followme:
#                    $ active_girl.flags.followme = True
#                "Stop following me" if active_girl.flags.followme:
#                    $ active_girl.flags.followme = False

#        "Change into another outfit":
#            python:
#                result = "category_main"
#                menu_lists = {
#                    "category_main": [
#                        ("Wear whatever you want", False),    
#                        ("Casual", "category_casual"),
#                        ("Dresses", "category_date"),
#                        ("Swimsuits", "category_swim"),
#                        ("Work", "category_work"),
#                        ("Thematic", "category_theme"),
#                        ("Misc", "category_misc"),
#                    ],
#                    "category_casual": [
#                        ("Casual clothes", "casual"),
#                        ("Sport clothes", "sport")
#                    ],
#                    "category_date": [
#                        ("Normal dress", "date")
#                    ],
#                    "category_swim": [
#                        ("Normal swimsuit", "swimsuit")
#                    ],
#                    "category_work": [],
#                    "category_theme": [],
#                    "category_misc": []
#                }

#                # ========== CASUAL CLOTHES ========== #
#                if active_girl.id in ["bree", "kylie", "minami", "sasha"]:
#                    menu_lists["category_casual"].append(("Sleep clothes", "sleep"))
#                if active_girl.id in ["aletta", "anna", "audrey", "bree", "hanna", "harmony", "kylie", "lavish", "lexi", "minami", "pella", "samantha", "sasha"]:
#                    menu_lists["category_casual"].append(("Underwear", "underwear"))
#                if active_girl.id in ["bree", "sasha"]:
#                    menu_lists["category_casual"].append(("Towel", "towel"))

#                # ========== DATE CLOTHES ========== #
#                if active_girl.flags.giftsexy_dress:
#                    menu_lists["category_date"].append(("Sexy dress", "sexydate"))
#                if active_girl.flags.giftslutty_dress:
#                    menu_lists["category_date"].append(("Slutty dress", "sluttydate"))

#                # ========== SWIM CLOTHES ========== #
#                if active_girl.flags.giftsexy_swimsuit:
#                    menu_lists["category_swim"].append(("Sexy swimsuit", "sexyswimsuit"))

#                # ========== WORK CLOTHES ========== #
#                if active_girl.id in ["aletta", "audrey", "ayesha", "camila", "cassidy", "hanna", "kleio", "lavish", "shiori"]:
#                    menu_lists["category_work"].append(("Normal Work", "work"))
#                if active_girl.id in ["aletta", "audrey", "ayesha", "hanna", "lavish", "shiori"]:
#                    menu_lists["category_work"].append(("Sexy Work", "sexywork"))
#                if active_girl.id in ["hanna", "harmony", "shiori"]:
#                    menu_lists["category_work"].append(("Stripper", "stripper"))

#                # ========== THEMATIC CLOTHES ========== #
#                menu_lists["category_theme"].append(("Wedding", "wedding"))
#                menu_lists["category_theme"].append(("Halloween", "halloween"))
#                if active_girl.id in ["aletta", "kleio", "lavish", "shiori"]:
#                    menu_lists["category_theme"].append(("Cosplay", "cosplay"))
#                if active_girl.id in ["bree", "minami", "sasha"]:
#                    menu_lists["category_theme"].append(("RPG", "rpg"))

#                # ========== CHARACTER SPECIFIC CLOTHES ========== #
#                if active_girl.id == "aletta":
#                    menu_lists["category_misc"].append(("Leather suit", "suit"))

#                elif active_girl.id == "ayesha":
#                    menu_lists["category_misc"].append(("Fight", "fight"))

#                elif active_girl.id == "bree":
#                    menu_lists["category_work"].append(("Maid", "maid"))
#                    menu_lists["category_work"].append(("Pink Maid", "pinkmaid"))
#                    menu_lists["category_theme"].append(("Karate", "karate"))
#                    menu_lists["category_misc"].append(("Bowsette", "bowsette"))
#                    menu_lists["category_misc"].append(("Apron", "apron"))
#                    
#                    menu_lists["category_main"].append(("Extra", "category_extra"))
#                    menu_lists["category_extra"] = []
#                    menu_lists["category_extra"].append(("Daddy", "daddy"))
#                    menu_lists["category_extra"].append(("Innocent casual", "innocentcasual"))
#                    menu_lists["category_extra"].append(("Innocent dress", "innocentdate"))
#                    menu_lists["category_extra"].append(("Innoncent swimsuit", "innocentswimsuit"))
#                    menu_lists["category_extra"].append(("Pure dress", "puredate"))
#                    menu_lists["category_extra"].append(("Slutty dress", "sluttydate"))
#                    menu_lists["category_extra"].append(("Back", "category_main"))

#                elif active_girl.id == "cassidy":
#                    menu_lists["category_swim"].append(("Normal swimsuit gold", "gold_swimsuit"))
#                    menu_lists["category_swim"].append(("Sexy swimsuit gold", "gold_sexyswimsuit "))

#                elif active_girl.id == "harmony":
#                    menu_lists["category_casual"].append(("Sexy Casual", "sexycasual"))
#                    menu_lists["category_swim"].append(("Alt swimsuit", "lpswimsuit"))
#                    menu_lists["category_work"].append(("Nun", "nun"))
#                    menu_lists["category_work"].append(("Sexy Nun", "sexynun"))

#                elif active_girl.id == "kylie":
#                    menu_lists["category_theme"].append(("Christmas", "christmas"))
#                    menu_lists["category_theme"].append(("Jail", "jail"))

#                elif active_girl.id == "minami":
#                    menu_lists["category_swim"].append(("Bikini", "bikini"))

#                elif active_girl.id == "pella":
#                    menu_lists["category_swim"].append(("Slutty swimsuit", "sluttyswimsuit"))

#                elif active_girl.id == "sasha":
#                    menu_lists["category_casual"].append(("Alt casual", "casual2"))
#                    menu_lists["category_misc"].append(("Rope", "rope"))

#                elif active_girl.id == "shiori":
#                    menu_lists["category_misc"].append(("Cow bikini", "cowkini"))

#                menu_lists["category_casual"].append(("Naked", "naked"))

#                menu_lists["category_main"].append(("Cancel", "cancel"))
#                menu_lists["category_casual"].append(("Back", "category_main"))
#                menu_lists["category_date"].append(("Back", "category_main"))
#                menu_lists["category_swim"].append(("Back", "category_main"))

#                if len(menu_lists["category_misc"]) > 0:
#                    menu_lists["category_misc"].append(("Back", "category_main"))
#                else:
#                    menu_lists["category_main"].pop(6)
#                    menu_lists.pop("category_misc")
#                if len(menu_lists["category_theme"]) > 0:
#                    menu_lists["category_theme"].append(("Back", "category_main"))
#                else:
#                    menu_lists["category_main"].pop(5)
#                    menu_lists.pop("category_theme")
#                if len(menu_lists["category_work"]) > 0:
#                    menu_lists["category_work"].append(("Back", "category_main"))
#                else:
#                    menu_lists["category_main"].pop(4)
#                    menu_lists.pop("category_work")
#                
#                while result not in ["cancel"]:
#                    if not result or "category" not in result:
#                        active_girl.flags.commandOutfit = result
#                        break

#                    result = renpy.display_menu(menu_lists[result])
# renpy.display_menu(items, *, interact=True, screen='choice', type='menu', _layer=None, args=None, kwargs=None)
# This displays a menu to the user. items should be a list of 2-item tuples. 
# In each tuple, the first item is a textual label, and the second item is the value to be returned if that item is selected.
# post-13234004 # post-17560334
