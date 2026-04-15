init python:
    class CG_BoardGames_Picker(object):
        def __call__(self, attr):
            games = {'dungeon', 'imperium', 'island', 'lovecraft', 'zombie'}
            if not attr & games:
                attr.add(randchoice(tuple(games)))
            
            if attr & {"bree", "sasha", "minami", "lexi", "audrey", "aletta", "mike", "samantha", "jack", "shiori"}:
                attr.add("01")
            elif attr & {"palla", "morgan", "lavish", "alexis", "cassidy", "camila", "victor", "shawn"}:
                attr.add("02")
            elif attr & {"harmony", "angela", "dwayne", "scottie", "ayesha", "kleio", "amy", "kat", "reona"}:
                attr.add("03")
            elif attr & {"anna", "ryan", "master", "danny", "kylie", "emma", "hanna", "cherie", "claire", "kiara"}:
                attr.add("04")
            
            if enable_debug_picker:
                renpy.log(f"CG_BoardGames_Picker results: {attr}")
            return attr

init 1:
    layeredimage board games:
        attribute_function Pickers([PubesPicker, PregnancyPicker, PiercingsPicker, HaircutPicker, CollarPicker, OutfitPicker, MCCGPicker, CG_BoardGames_Picker], clear_npc=True, piercings_prefix=True)

        attribute naked null
        attribute mc_naked null
        attribute casual null
        attribute purecasual null
        attribute nohaircut null
        attribute boobjob null
        attribute pregnant null
        attribute collar null
        attribute makeup null
        attribute pubes null
        attribute armpits null

        group dicks:
            attribute mc_big null
            attribute mc_medium null
            attribute mc_small null

        group bg auto

        group couch_npc auto
        group couch_boobjob auto if_all ["boobjob", "naked"]
        group couch_pregnancy auto if_all ["pregnant", "naked"]
        group couch_collars auto if_any "collar"
        group couch_haircuts auto variant "nohaircut" if_any "nohaircut"
        group couch_haircuts auto variant "haircut" if_any "haircut"

        group multiple auto variant couch_piercings_under
        group multiple auto variant couch_piercings_under_bb when boobjob
        group multiple auto variant couch_piercings_under_notbb when not boobjob

        group couch_outfits_casual auto if_any "casual" if_not "naked"
        group couch_outfits_casual auto variant "boobjob" if_all ["boobjob", "casual"] if_not "naked"
        group couch_outfits_casual auto variant "pregnant" if_all ["pregnant", "casual"] if_not "naked"


        group couch_behind_npc auto
        group couch_behind_boobjob auto if_all ["boobjob", "naked"]
        group couch_behind_pregnancy auto if_all ["pregnant", "naked"]
        group couch_behind_collars auto if_any "collar"
        group couch_behind_haircuts auto variant "nohaircut" if_any "nohaircut"
        group couch_behind_haircuts auto variant "haircut" if_any "haircut"

        group multiple auto variant couch_behind_piercings_under
        group multiple auto variant couch_behind_piercings_under_bb when boobjob
        group multiple auto variant couch_behind_piercings_under_notbb when not boobjob

        group couch_behind_outfits_casual auto if_any "casual" if_not "naked"
        group couch_behind_outfits_casual auto variant "boobjob" if_all ["boobjob", "casual"] if_not "naked"
        group couch_behind_outfits_casual auto variant "pregnant" if_all ["pregnant", "casual"] if_not "naked"

        group couch_behind_outfits_purecasual auto if_any "purecasual" if_not "naked"
        group couch_behind_outfits_purecasual auto variant "pregnant" if_all ["pregnant", "purecasual"] if_not "naked"

        group couch_behind_acc auto if_not "naked"


        group couch_bot_morgan auto
        group couch_bot_morgan auto variant "pregnant" if_all "pregnant"
        group couch_top_morgan auto
        group couch_top_morgan auto variant "pregnant" if_all "pregnant"
        group couch_makeup auto if_any "makeup"

        group multiple auto variant couch_piercings
        group multiple:
            attribute minami_clit null
            attribute minami_ears null


        group mc auto variant "01" if_any "01"
        group mc auto variant "02" if_any "02"
        group mc auto variant "03" if_any "03"
        group mc auto variant "04" if_any "04"

        group mchaircuts_01 auto if_all ["breemc", "01"]
        group mchaircuts_02 auto if_all ["breemc", "02"]
        group mchaircuts_03 auto if_all ["breemc", "03"]
        group mchaircuts_04 auto if_all ["breemc", "04"]

        group mcoutfits_01 auto variant "mikemc" if_all ["mikemc", "01"] if_not "mc_naked"
        group mcoutfits_01 auto variant "breemc" if_all ["breemc", "01"] if_not "mc_naked"

        group mcoutfits_02 auto variant "mikemc" if_all ["mikemc", "02"] if_not "mc_naked"
        group mcoutfits_02 auto variant "breemc" if_all ["breemc", "02"] if_not "mc_naked"

        group mcoutfits_03 auto variant "mikemc" if_all ["mikemc", "03"] if_not "mc_naked"
        group mcoutfits_03 auto variant "breemc" if_all ["breemc", "03"] if_not "mc_naked"

        group mcoutfits_04 auto variant "mikemc" if_all ["mikemc", "04"] if_not "mc_naked"
        group mcoutfits_04 auto variant "breemc" if_all ["breemc", "04"] if_not "mc_naked"

        group mc_fg_01 auto if_any "01"


        group couch_ahead_npc auto
        group couch_ahead_boobjob auto if_all ["boobjob", "naked"]
        group couch_ahead_pregnancy auto if_all ["pregnant", "naked"]
        group couch_ahead_collars auto if_any "collar"
        group couch_ahead_haircuts auto variant "nohaircut" if_any "nohaircut"
        group couch_ahead_haircuts auto variant "haircut" if_any "haircut"

        group multiple auto variant couch_ahead_piercings_under
        group multiple auto variant couch_ahead_piercings_under_bb when boobjob
        group multiple auto variant couch_ahead_piercings_under_notbb when not boobjob

        group couch_ahead_outfits_casual auto if_any "casual" if_not "naked"
        group couch_ahead_outfits_casual auto variant "boobjob" if_all ["boobjob", "casual"] if_not "naked"
        group couch_ahead_outfits_casual auto variant "pregnant" if_all ["pregnant", "casual"] if_not "naked"


        group table_npc auto
        group table_boobjob auto if_all ["boobjob", "naked"]
        group table_pubes auto if_all ["pubes", "naked"]
        group table_armpits auto if_all ["armpits"]
        group table_pregnancy auto if_all ["pregnant", "naked"]
        group table_collars auto if_any "collar"
        group table_haircuts auto variant "nohaircut" if_any "nohaircut"
        group table_haircuts auto variant "haircut" if_any "haircut"

        group multiple auto variant table_piercings_under
        group multiple auto variant table_piercings_under_bb when boobjob
        group multiple auto variant table_piercings_under_notbb when not boobjob

        group table_outfits_casual auto if_any "casual" if_not "naked"
        group table_outfits_casual auto variant "boobjob" if_all ["boobjob", "casual"] if_not "naked"
        group table_outfits_casual auto variant "pregnant" if_all ["pregnant", "casual"] if_not "naked"

        group multiple auto variant table_piercings
        group multiple:
            attribute hanna_clit null
            attribute hanna_navel null
            attribute hanna_nipples null
            attribute hanna_tongue null


        group table auto


        group boardgames:
            attribute dungeon null
            attribute imperium null
            attribute island null
            attribute lovecraft null
            attribute zombie null

        group boardgame auto variant "dungeon" if_any "dungeon"
        group boardgame auto variant "imperium" if_any "imperium"
        group boardgame auto variant "island" if_any "island"
        group boardgame auto variant "lovecraft" if_any "lovecraft"
        group boardgame auto variant "zombie" if_any "zombie"

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
