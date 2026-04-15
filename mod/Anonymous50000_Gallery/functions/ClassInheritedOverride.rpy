init -14 python:

    # property $ Girl.fertility_modifier = f3rtil_mod
    # property $ Girl.fertility = fert1l_mod
    # Girl = ch4ng3_pr0p3rty(Girl)

    Game.set_new_game_plus = set_new_game_plus_mod # method
    Person.get_clothes = get_clothes_mod
    Person.set_room = set_room_mod
    Person.get_activity = get_activity_mod

init -15 python:

    # def ch4ng3_pr0p3rty(cls):
        # setattr(cls, "fertility", property(lambda x: 3))
        # setattr(cls, "fertility_modifier", property(lambda x: 1))
        # setattr(Girl, "fertility", property(lambda x: int(abs(fmod))))
        # return cls

####original cls Game####
    def set_new_game_plus_mod(self):
        import copy
        global persitempbear_attack, persitempbird_attack, persitempcharm, persitempdifficulty
        global persitempdog_attack, persitempfitness, persitempknowledge, persitemplast_mc_female_name
        global persitemplast_mc_male_name, persitempmoney, persitempmute_characters, persitempnotifications
        global persitemppregnancy_end, persitemppregnancy_notification, persitemproom_display, persitempsexperience
        global persitempshark_attack, persitempstart_plus, persitempvalzer #selected_item import the variables so the function can check and change them
        if persitempvalzer:
            if persistent._hasattr("notifications"):
                persistent.notifications = persitempnotifications
            if persistent._hasattr("bear_attack"): # yesno
                persistent.bear_attack = persitempbear_attack
            if persistent._hasattr("bird_attack"):
                persistent.bird_attack = persitempbird_attack
            if persistent._hasattr("charm"):
                persistent.charm = persitempcharm
            if persistent._hasattr("difficulty"):
                persistent.difficulty = persitempdifficulty
            if persistent._hasattr("dog_attack"):
                persistent.dog_attack = persitempdog_attack
            if persistent._hasattr("fitness"):
                persistent.fitness = persitempfitness
            if persistent._hasattr("knowledge"):
                persistent.knowledge = persitempknowledge
            if persistent._hasattr("last_mc_female_name"):
                persistent.last_mc_female_name = persitemplast_mc_female_name
            if persistent._hasattr("last_mc_male_name"):
                persistent.last_mc_male_name = persitemplast_mc_male_name
            if persistent._hasattr("money"):
                persistent.money = persitempmoney
            if persistent._hasattr("mute_characters"):
                persistent.mute_characters = persitempmute_characters
            if persistent._hasattr("pregnancy_end"):
                persistent.pregnancy_end = persitemppregnancy_end
            if persistent._hasattr("pregnancy_notification"):
                persistent.pregnancy_notification = persitemppregnancy_notification
            if persistent._hasattr("room_display"):
                persistent.room_display = persitemproom_display
            if persistent._hasattr("sexperience"):
                persistent.sexperience = persitempsexperience
            if persistent._hasattr("shark_attack"):
                persistent.shark_attack = persitempshark_attack
            if persistent._hasattr("start_plus"):
                Anonymous50000_output.infoPrint(persitempstart_plus)
                persistent.start_plus = persitempstart_plus
            if persistent.talk_subjects:
                persistent.talk_subjects = list(
                    set(persitemptalk_subjects).union(
                        [subject.name for subject in hero.talk_subjects_known]
                    )
                )
            if persistent.skills:
                persistent.skills = copy.deepcopy(persitempskills)
            renpy.save_persistent()
            persitempvalzer = False
        else: # if not game.flags.cheat
            persistent.start_plus = True
            if not persistent.fitness or hero.fitness > persistent.fitness:
                persistent.fitness = hero.fitness.val
            if not persistent.knowledge or hero.knowledge > persistent.knowledge:
                persistent.knowledge = hero.knowledge.val
            if not persistent.charm or hero.charm > persistent.charm:
                persistent.charm = hero.charm.val
            if not persistent.money or hero.money > persistent.money:
                persistent.money = hero.money.val
            if (
            not persistent.sexperience
            or hero.base_sexperience > persistent.sexperience
        ):
                persistent.sexperience = hero.base_sexperience
            if not persistent.talk_subjects:
                persistent.talk_subjects = [
                subject.name for subject in hero.talk_subjects_known
            ]
            else:
                persistent.talk_subjects = list(
                set(persistent.talk_subjects).union(
                    [subject.name for subject in hero.talk_subjects_known]
                )
            )
            if not persistent.skills:
                persistent.skills = {
                skill_id: hero.skills[skill_id].value for skill_id in YAML_SKILLS
            }
            else:
                for skill_id in YAML_SKILLS:
                    if YAML_SKILLS[skill_id].transferable is True and (
                    skill_id not in persistent.skills
                    or hero.skills[skill_id].value > persistent.skills[skill_id]
                ):
                        persistent.skills[skill_id] = hero.skills[skill_id].value
            return
#        def new_week(self):
#                    if g.flags.last_date_day <= 0 and g.sexperience <= 0:
#                        continue
#                    loss_from_date = (self.days_played - g.flags.last_date_day) // 7
#                    loss_from_sex = (self.days_played - g.sexperience.last) // 7
#                    amount_lost = min(loss_from_date, loss_from_sex)
#                    g.love = g.love - amount_lost if g.love > 0 else g.love
#                    g.sub = (
#                        g.sub - amount_lost
#                        if g.sub > 0
#                        else g.sub + amount_lost
#                        if g.sub < 0
#                        else g.sub
#            self.new_day()
return  ####

# MonkOne 2025 10 12 at 8:44 AM 
# 228 Here is a label to move date/appointments to current day:
label move_appointment_to_today:
    $ renpy.dynamic("appointment", "day")
    python:
        choices = []
        for day in hero.calendar.appointments:
            if game.days_played == day:
                continue
            if len(hero.calendar.appointments[day]) >0:
                for appointment in hero.calendar.appointments[day]:
                    choices.append((appointment.name, (day, appointment)))
    if len(choices) >0:
        $ narrator("Which appointment should I move ?", interact=False)
        $ day, appointment = renpy.display_menu(choices)
        $ hero.calendar.add(game.days_played,appointment)
        $ hero.calendar.remove(day, appointment, cancelled=False)

####original class npc####
init -14 python:

    class Girl(Registry, Person):
        def __init__(self, id, yaml):
            super(Girl, self).__init__(id, yaml)
        
        @property
        def fertility_modifier(self):
            return (
            0
            if ("barren" in self.traits or self.flags.pill or self.is_visibly_pregnant)
            else 0.5
            if "low fertility" in self.traits
            else 1.5
            if "fertile" in self.traits
            else 1
        )    #    Alternative Fallback Version
        #    traits = self.traits or []  # fallback if None
        #    flags = self.flags or None
        #    if ("barren" in traits) or (flags and flags.pill) or self.is_visibly_pregnant:
        #        return 0
        #    elif "low fertility" in traits:
        #        return 0.5
        #    elif "fertile" in traits:
        #        return 1.5
        #    else:
        #        return 1
####edited properties(make some condition)
        @property
        def fertility(self):
            # tgt = self.name # Palla != self.id palla # case sensitive
            if self.id == "aletta":
                if fer_over_aletta == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_aletta))
            elif self.id == "alexis":
                if fer_over_alexis == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_alexis))
            elif self.id == "amy":
                if fer_over_amy == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_amy))
            elif self.id == "angela":
                if fer_over_angela == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_angela))
            elif self.id == "anna":
                if fer_over_anna == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_anna))
            elif self.id == "audrey":
                if fer_over_audrey == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_audrey))
            elif self.id == "ayesha":
                if fer_over_ayesha == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_ayesha))
            elif self.id == "bree":
                if fer_over_bree == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_bree))
            elif self.id == "camila":
                if fer_over_camila == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_camila))
            elif self.id == "cassidy":
                if fer_over_cassidy == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_cassidy))
            elif self.id == "cherie":
                if fer_over_cherie == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_cherie))
            elif self.id == "emma":
                if fer_over_emma == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_emma))
            elif self.id == "hanna":
                if fer_over_hanna == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_hanna))
            elif self.id == "harmony":
                if fer_over_harmony == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_harmony))
            elif self.id == "kat":
                if fer_over_kat == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_kat))
            elif self.id == "kleio":
                if fer_over_kleio == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_kleio))
            elif self.id == "kylie":
                if fer_over_kylie == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_kylie))
            elif self.id == "lavish":
                if fer_over_lavish == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_lavish))
            elif self.id == "lexi":
                if fer_over_lexi == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_lexi))
            elif self.id == "minami":
                if fer_over_minami == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_minami))
            elif self.id == "morgan":
                if fer_over_morgan == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_morgan))
            elif self.id == "palla":
                if fer_over_palla == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_palla))
            elif self.id == "reona":
                if fer_over_reona == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_reona))
            elif self.id == "samantha":
                if fer_over_samantha == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_samantha))
            elif self.id == "sasha":
                if fer_over_sasha == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_sasha))
            elif self.id == "shiori":
                if fer_over_shiori == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_shiori))
            elif self.id == "claire":
                if fer_over_claire == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_claire))
            elif self.id == "kiara":
                if fer_over_kiara == False:
                    return int(
                        max(
                            abs((game.days_played + self.birthday[1]) % 28 - 13) / 14.0 * 100 - 50,
                            0,
                        )
                        * self.fertility_modifier
                    )
                else:
                    return int(abs(fmod_kiara))
           #  if girl == "violaine":
####        
        def impregnate(self, force=False, x="left", y="top"):
            if game.flags.nopreg or self.flags.nopreg:
                return False            
            if (
            self.counters.pregnant == 0
            and not self.flags.NPCpregnancy
            and (force or (randint(1, 100) <= self.fertility * hero.fertility_modifier))
        ):
                self.set_counter("pregnant")
                self.flags.pregnancies_number += 1
                self.flags.pregrequest = False
                if persistent.pregnancy_notification:
                    renpy.show(
                    f"fx impregnate rnd{randint(1, 5)}",
                    at_list=[
                        impregnate_display(
                            0.05 if x == "left" else 0.95, 0.05 if y == "top" else 0.95
                        )
                    ],
                )
                return True
            return False
        
        @property
        def pregnant(self):
            return self.counters.pregnant >= 1
        
        @property
        def is_visibly_pregnant(self):
            return self.counters.pregnant >= 9 or self.flags.NPCpregnancy
        
        def unpreg(self):
            self.counters.pregnant = None
            self.flags.toldpreg = False
            self.flags.NPCpregnancy = False
        
        def set_girlfriend(self):
            self.flags.girlfriend = True
            self.flags.girlfriend_day = game.days_played
            if self.status in ["friend", "roommate", "coworker", "pet", "ex-girlfriend"]:
                self.status = "girlfriend"
        
        def set_fiance(self):
            self.flags.engagedmike = True
            self.flags.engagedmc = True
            hero.lose_item("wedding_ring")
            if self.status in [
            "friend",
            "roommate",
            "coworker",
            "girlfriend",
            "ex-girlfriend",
        ]:
                self.status = "fiance"
        
        def cancel_fiance(self):
            self.flags.engagedmike = False
            self.flags.engagedmc = False
            if self.status == "fiance":
                self.status = self.flags.previous_status
            self.love -= 25
            self.sub -= 25
        
        def force_condom_use(self, love, drinks, sub):
            """
        Return False if:
          - on pill
          - pregnant
          - drunk (girl.flags.drinks)
          - on drugs
          - girl's love is higher or equal than love parameter
          - sub parameter is passed and girl's sub is higher or equal than sub parameter
        """
            if self.pregnant:
                return False
            if self.flags.pill:
                return False
            if self.flags.drinks >= drinks:
                return False
            if self.flags.drugs:
                return False
            if self.love >= love:
                return False
            if sub and self.sub >= sub:
                return False
            return True

           #  if guy == "danny":
           #  if guy == "dwayne":
           #  if guy == "dylan":
           #  if guy == "jack":
           #  if guy == "master":
           #  if guy == "mike":
           #  if guy == "ryan":
           #  if guy == "scottie":
           #  if guy == "shawn":
           #  if guy == "victor":
