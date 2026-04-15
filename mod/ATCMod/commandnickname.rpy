label n1ck_g1rl:
    menu:
        "About what we call each other" if hero.gender == 'male':
            menu:
                "Call me Master" if active_girl.flags.mikeNickname not in nickname_master:
                    $ active_girl.flags.mikeNickname = "Master"
                "Stop calling me Master" if active_girl.flags.mikeNickname in nickname_master:
                    $ active_girl.flags.mikeNickname = None

                "Call me Daddy" if active_girl.flags.mikeNickname not in nickname_daddy:
                    $ active_girl.flags.mikeNickname = "Daddy"
                "Stop calling me Daddy" if active_girl.flags.mikeNickname in nickname_daddy:
                    $ active_girl.flags.mikeNickname = None

                "Call me Sweetie" if active_girl.flags.mikeNickname not in nickname_sweetie:
                    $ active_girl.flags.mikeNickname = "Sweetie"
                "Stop calling me Sweetie" if active_girl.flags.mikeNickname in nickname_sweetie:
                    $ active_girl.flags.mikeNickname = None

                "Call me Handsome" if active_girl.flags.mikeNickname not in nickname_handsome:
                    $ active_girl.flags.mikeNickname = "Handsome"
                "Stop calling me Handsome" if active_girl.flags.mikeNickname in nickname_handsome:
                    $ active_girl.flags.mikeNickname = None

                "Call me Bro" if active_girl.flags.mikeNickname not in nickname_bro:
                    $ active_girl.flags.mikeNickname = "Bro"
                "Stop calling me Bro" if active_girl.flags.mikeNickname in nickname_bro:
                    $ active_girl.flags.mikeNickname = None

                "Call me Stud" if active_girl.flags.mikeNickname not in nickname_stud:
                    $ active_girl.flags.mikeNickname = "Stud"
                "Stop calling me Stud" if active_girl.flags.mikeNickname in nickname_stud:
                    $ active_girl.flags.mikeNickname = None

                "Call me Husband" if active_girl.flags.mikeNickname not in nickname_husband:
                    $ active_girl.flags.mikeNickname = "Husband"
                "Stop calling me Husband" if active_girl.flags.mikeNickname in nickname_husband:
                    $ active_girl.flags.mikeNickname = None

                "Talk about personal nickname" if renpy.has_label(f"command_nickname_{active_girl.id.lower()}"):
                    call expression "command_nickname_" + active_girl.id.lower()
                "Cancel":
                    $ hero.cancel_activity()

        "Gift Audrey a collar" if active_girl.id.lower() == "audrey":
            call audrey_gift_collar_male

        "Fix Bree Name Error" if active_girl.id.lower() == "bree":
            call setmame_mod
        "Cancel":

            $ hero.cancel_activity()
    $ renpy.hide(active_girl.id)
    return

