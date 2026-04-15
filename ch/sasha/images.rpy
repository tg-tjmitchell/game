init 1:
    layeredimage sasha:
        attribute_function Pickers([PositionPicker, OutfitPicker, CollarPicker, PregnancyPicker, HaircutPicker, PubesPicker, PiercingsPicker],npc=sasha)


        attribute idle null


        attribute noacc null
        group acc_back auto if_not ["noacc", "naked", "bottomless"]


        attribute pregnant null
        group position auto if_not ["pregnant"]
        group position auto variant "pregnant" if_any ["pregnant"]

        attribute blush


        group exp auto:
            attribute normal default


        attribute haircut null
        attribute nohaircut null
        group haircut auto if_any ["haircut"] if_not ["halloween"]
        group haircut auto variant "bb" if_all ["haircut", "boobjob"] if_not ["halloween"]


        group wig auto if_any ["halloween"]
        group wig auto variant "bb" if_all ["halloween", "boobjob"]


        attribute boobjob null
        attribute noboobjob null
        group bb auto if_any ["boobjob"]


        attribute pubes if_not ["pregnant"]
        group pubes auto if_any ["pubes"]


        group acc_tattoo auto


        group multiple auto variant piercings_body
        group multiple auto variant piercings_body_a when a and not boobjob
        group multiple auto variant piercings_body_a_bb when a and boobjob
        group multiple auto variant piercings_body_b when b and not boobjob
        group multiple auto variant piercings_body_b_bb when b and boobjob


        attribute lips null
        attribute tongue null
        group multiple auto variant piercings_face when not sluttydate
        group multiple auto variant piercings_face_sluttydate when sluttydate


        group fx auto


        attribute naked null

        group stockings auto if_not ["bottomless", "naked"]

        attribute bottomless null
        group bot auto variant "a" if_any ["a"] if_not ["pregnant", "bottomless", "naked", "strapon"]
        group bot auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["bottomless", "naked", "strapon"]
        group bot auto variant "b" if_any ["b"] if_not ["pregnant", "bottomless", "naked", "strapon"]
        group bot auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["bottomless", "naked", "strapon"]

        attribute topless null
        group top auto variant "a" if_any ["a"] if_not ["boobjob", "pregnant", "topless", "naked"]
        group top auto variant "a_bb" if_all ["a", "boobjob"] if_not ["pregnant", "topless", "naked"]
        group top auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["boobjob", "topless", "naked"]
        group top auto variant "a_pregnant_bb" if_all ["a", "boobjob", "pregnant"] if_not ["topless", "naked"]
        group top auto variant "b" if_any ["b"] if_not ["boobjob", "pregnant", "topless", "naked"]
        group top auto variant "b_bb" if_all ["b", "boobjob"] if_not ["pregnant", "topless", "naked"]
        group top auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["boobjob", "topless", "naked"]
        group top auto variant "b_pregnant_bb" if_all ["b", "boobjob", "pregnant"] if_not ["topless", "naked"]


        group bot auto variant "a" if_all ["a", "strapon"] if_not ["pregnant"]
        group bot auto variant "a_pregnant" if_all ["a", "pregnant", "strapon"] if_not ["bottomless"]
        group bot auto variant "b" if_all ["b", "strapon"] if_not ["pregnant"]
        group bot auto variant "b_pregnant" if_all ["b", "pregnant", "strapon"] if_not ["bottomless"]


        group acc_bot auto variant "a" if_any ["a"] if_not ["pregnant", "bottomless", "naked", "noacc"]
        group acc_bot auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["bottomless", "naked", "noacc"]
        group acc_bot auto variant "b" if_any ["b"] if_not ["pregnant", "bottomless", "naked", "noacc"]
        group acc_bot auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["bottomless", "naked", "noacc"]


        group acc_top auto variant "a" if_any ["a"] if_not ["boobjob", "topless", "naked", "noacc"]
        group acc_top auto variant "a_bb" if_all ["a", "boobjob"] if_not ["topless", "naked", "noacc"]
        group acc_top auto variant "b" if_any ["b"] if_not ["boobjob", "topless", "naked", "noacc"]
        group acc_top auto variant "b_bb" if_all ["b", "boobjob"] if_not ["topless", "naked", "noacc"]


        group acc_arm auto variant "a" if_any ["a"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_arm auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["naked", "noacc", "topless"]
        group acc_arm auto variant "b" if_any ["b"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_arm auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["naked", "noacc", "topless"]


        group acc_hand auto variant "a" if_any ["a"] if_not ["boobjob", "pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "a_bb" if_all ["a", "boobjob"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["boobjob", "naked", "noacc", "topless"]
        group acc_hand auto variant "b" if_any ["b"] if_not ["boobjob", "pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "b_bb" if_all ["b", "boobjob"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["boobjob", "naked", "noacc", "topless"]


        group acc_head auto if_not ["naked", "noacc", "topless"]





        attribute collar


        group necklace auto if_not ["collar"]


        attribute leash if_any ["collar"]
        attribute leash2 if_any ["collar"]


        group arm auto
        group arm auto variant "a" if_any ["a"] if_not ["bb"]
        group arm auto variant "b" if_any ["b"] if_not ["bb"]
        group arm auto variant "a_bb" if_all ["a", "bb"]
        group arm auto variant "b_bb" if_all ["b", "bb"]


    layeredimage sasha close:
        yalign 0.14
        attribute_function Pickers([PositionPicker, OutfitPicker, CollarPicker, PregnancyPicker, HaircutPicker, PubesPicker, PiercingsPicker],npc=sasha)


        attribute idle null


        attribute noacc null
        group acc_back auto if_not ["noacc", "naked", "bottomless"]


        attribute pregnant null
        group position auto if_not ["pregnant"]
        group position auto variant "pregnant" if_any ["pregnant"]


        attribute blush
        group exp auto:
            attribute normal default


        attribute haircut null
        attribute nohaircut null
        group haircut auto if_any ["haircut"] if_not ["halloween"]
        group haircut auto variant "bb" if_all ["haircut", "boobjob"] if_not ["halloween"]


        group wig auto if_any ["halloween"]
        group wig auto variant "bb" if_all ["halloween", "boobjob"]


        attribute boobjob null
        attribute noboobjob null
        group bb auto if_any ["boobjob"]


        attribute pubes if_not ["pregnant"]
        group pubes auto if_any ["pubes"]


        group acc_tattoo auto


        group multiple auto variant piercings_body
        group multiple auto variant piercings_body_a when a and not boobjob
        group multiple auto variant piercings_body_a_bb when a and boobjob
        group multiple auto variant piercings_body_b when b and not boobjob
        group multiple auto variant piercings_body_b_bb when b and boobjob


        attribute lips null
        attribute tongue null
        group multiple auto variant piercings_face when not sluttydate
        group multiple auto variant piercings_face_sluttydate when sluttydate


        group fx auto


        attribute naked null

        group stockings auto if_not ["bottomless", "naked"]

        attribute bottomless null
        group bot auto variant "a" if_any ["a"] if_not ["pregnant", "bottomless", "naked"]
        group bot auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["bottomless", "naked"]
        group bot auto variant "b" if_any ["b"] if_not ["pregnant", "bottomless", "naked"]
        group bot auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["bottomless", "naked"]

        attribute topless null
        group top auto variant "a" if_any ["a"] if_not ["boobjob", "pregnant", "topless", "naked"]
        group top auto variant "a_bb" if_all ["a", "boobjob"] if_not ["pregnant", "topless", "naked"]
        group top auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["boobjob", "topless", "naked"]
        group top auto variant "a_pregnant_bb" if_all ["a", "boobjob", "pregnant"] if_not ["topless", "naked"]
        group top auto variant "b" if_any ["b"] if_not ["boobjob", "pregnant", "topless", "naked"]
        group top auto variant "b_bb" if_all ["b", "boobjob"] if_not ["pregnant", "topless", "naked"]
        group top auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["boobjob", "topless", "naked"]
        group top auto variant "b_pregnant_bb" if_all ["b", "boobjob", "pregnant"] if_not ["topless", "naked"]


        group acc_bot auto variant "a" if_any ["a"] if_not ["pregnant", "bottomless", "naked", "noacc"]
        group acc_bot auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["bottomless", "naked", "noacc"]
        group acc_bot auto variant "b" if_any ["b"] if_not ["pregnant", "bottomless", "naked", "noacc"]
        group acc_bot auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["bottomless", "naked", "noacc"]


        group acc_top auto variant "a" if_any ["a"] if_not ["boobjob", "topless", "naked", "noacc"]
        group acc_top auto variant "a_bb" if_all ["a", "boobjob"] if_not ["topless", "naked", "noacc"]
        group acc_top auto variant "b" if_any ["b"] if_not ["boobjob", "topless", "naked", "noacc"]
        group acc_top auto variant "b_bb" if_all ["b", "boobjob"] if_not ["topless", "naked", "noacc"]


        group acc_arm auto variant "a" if_any ["a"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_arm auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["naked", "noacc", "topless"]
        group acc_arm auto variant "b" if_any ["b"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_arm auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["naked", "noacc", "topless"]


        group acc_hand auto variant "a" if_any ["a"] if_not ["boobjob", "pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "a_bb" if_all ["a", "boobjob"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "a_pregnant" if_all ["a", "pregnant"] if_not ["boobjob", "naked", "noacc", "topless"]
        group acc_hand auto variant "b" if_any ["b"] if_not ["boobjob", "pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "b_bb" if_all ["b", "boobjob"] if_not ["pregnant", "naked", "noacc", "topless"]
        group acc_hand auto variant "b_pregnant" if_all ["b", "pregnant"] if_not ["boobjob", "naked", "noacc", "topless"]


        group acc_head auto if_not ["naked", "noacc", "topless"]





        attribute collar


        group necklace auto if_not ["collar"]


        attribute leash if_any ["collar"]
        attribute leash2 if_any ["collar"]


        group arm auto
        group arm auto variant "a" if_any ["a"] if_not ["bb"]
        group arm auto variant "b" if_any ["b"] if_not ["bb"]
        group arm auto variant "a_bb" if_all ["a", "bb"]
        group arm auto variant "b_bb" if_all ["b", "bb"]

    layeredimage sasha smartphone:
        always "sasha_smartphone"

    layeredimage sasha ending:
        attribute_function Pickers([CollarPicker, HaircutPicker, EndingKidPicker], npc=sasha)

        attribute sasha


        attribute nohaircut
        attribute haircut
        attribute boobjob
        attribute collar
        always "sasha_ending_mike"


        attribute kid

    layeredimage sasha strap:
        attribute_function Pickers([HaircutPicker, PregnancyPicker, CollarPicker, PiercingsPicker], npc=sasha)

        attribute pubes null
        attribute tongue null

        always "sasha_strap_bg"

        always "sasha_strap_dick" if_not ["breesuck"]

        group cum auto:
            attribute cum
            attribute precum

        always "sasha_strap_body"

        attribute pregnant

        always "sasha_strap_hand" if_not ["breesuck"]

        attribute boobjob

        attribute haircut

        attribute collar

        group multiple auto variant piercings
        group multiple auto variant piercings_boobjob when boobjob
        group multiple auto variant piercings_noboobjob when not boobjob

        group exp auto:
            attribute normal default

        attribute bree

        group bree auto:
            if_any "bree"
            attribute breesmile default

        group cum auto:
            attribute cumbree

        attribute light

    layeredimage sasha kiss:
        attribute_function Pickers([OutfitPicker, HaircutPicker, PregnancyPicker, CollarPicker, PiercingsPicker, MCCGPicker], npc=sasha)

        group dicks:
            attribute mc_big null
            attribute mc_medium null
            attribute mc_small null


        group base auto if_not ["bowsette"]
        always "sasha_kiss_base_bowsette" if_any ["bowsette"]

        group arms auto variant "mikemc" if_any "mikemc" if_not ["naked"]
        group arms auto variant "breemc" if_any "breemc" if_not ["naked"]


        group pregnancy auto variant "mikemc" if_any "mikemc"
        group pregnancy auto variant "breemc" if_any "breemc"


        attribute noboobjob null
        group body auto variant "mikemc" if_any "mikemc"
        group body auto variant "breemc" if_any "breemc"


        attribute nohaircut null
        attribute mc_nohaircut null
        group hairs auto variant "mikemc" if_any "mikemc"
        group multiple auto variant hairs_breemc when breemc:
            attribute mc_haircut when not bowsette


        group acc_blindfold auto if_not ["naked"]
        group multiple auto variant accessories_mikemc when mikemc and not naked
        group multiple auto variant accessories_breemc when breemc and not naked


        group wigs auto variant "mikemc" if_any "mikemc"
        group wigs auto variant "breemc" if_any "breemc"


        group multiple auto variant piercings_mikemc when mikemc
        group multiple:
            attribute lips null
            attribute navel null
            attribute pregnant_navel null
            attribute tongue null
            attribute clit null
        group multiple auto variant piercings_breemc when breemc
        group multiple:
            attribute lips null
            attribute navel null
            attribute pregnant_navel null
            attribute tongue null
            attribute clit null
            attribute mc_ears null
        group multiple auto variant piercings_mikemc_boobjob when boobjob and mikemc
        group multiple auto variant piercings_breemc_boobjob when boobjob and breemc
        group multiple auto variant piercings_mikemc_noboobjob when mikemc and not boobjob
        group multiple auto variant piercings_breemc_noboobjob when breemc and not boobjob

        group mcoutfits auto variant "mikemc" if_any "mikemc" if_not ["boobjob", "naked"]
        group mcoutfits auto variant "mikemc_boobjob" if_all ["boobjob", "mikemc"] if_not ["naked"]


        attribute naked null
        attribute topless null
        group outfits auto variant "mikemc" if_any "mikemc" if_not ["boobjob", "pregnant", "naked", "topless"]
        group outfits auto variant "breemc" if_any "breemc" if_not ["boobjob", "naked", "topless"]
        group outfits auto variant "mikemc_boobjob" if_all ["boobjob", "mikemc"] if_not ["pregnant", "naked", "topless"]
        group outfits auto variant "breemc_boobjob" if_all ["boobjob", "breemc"] if_not ["naked", "topless"]
        group outfits auto variant "mikemc_pregnant" if_all ["pregnant", "mikemc"] if_not ["boobjob", "naked", "topless"]
        group outfits auto variant "breemc_pregnant" if_all ["pregnant", "breemc"] if_not ["boobjob", "naked", "topless"]
        group outfits auto variant "mikemc_boobjob_pregnant" if_all ["boobjob", "pregnant", "mikemc"] if_not ["naked", "topless"]
        group outfits auto variant "breemc_boobjob_pregnant" if_all ["boobjob", "pregnant", "breemc"] if_not ["naked", "topless"]


        group skirt auto variant "mikemc" if_any "mikemc" if_not ["naked"]

        attribute mc_pregnant null
        group mcoutfits auto variant "breemc" if_any "breemc" if_not ["naked"]
        group mcoutfits auto variant "breemc_mc_pregnant" if_all ["mc_pregnant", "breemc"] if_not ["naked"]

        group multiple auto variant collars_mikemc when mikemc and not rpg
        group multiple auto variant collars_breemc when breemc and not rpg

        attribute cum

        if sasha.flags.engagedmike:
            "sasha_kiss_accessories_mikemc_ring"




    layeredimage sasha bj:
        attribute_function Pickers([PregnancyPicker, CollarPicker, HaircutPicker, PiercingsPicker], npc=sasha)

        always:
            "sasha_bj_bg"

        always:
            "sasha_bj_sasha"

        group beads auto:
            attribute nobeads null default


        attribute pregnant
        attribute haircut
        attribute nohaircut null
        attribute boobjob

        group exp auto variant "dickout" if_any ["dickout", "nodick"]:
            attribute open default
        group exp auto variant "dickin" if_any "dickin":
            attribute open default

        group outfit auto if_not ["boobjob", "pregnant"]:
            attribute naked null default

        group outfit auto variant "boobjob" if_any "boobjob" if_not "pregnant":
            attribute naked null default

        group outfit auto variant "pregnant" if_any "pregnant" if_not "boobjob":
            attribute naked null default

        group outfit auto variant "boobjob_pregnant" if_all ["boobjob","pregnant"]:
            attribute naked null default

        attribute collar if_any ["collar"]

        group multiple auto variant piercings
        group multiple:
            attribute navel null
            attribute pregnant_navel null
        group piercings auto variant "boobjob" if_any "boobjob"
        group piercings auto variant "noboobjob" if_not "boobjob"

        group dick auto if_any "mike":
            attribute dickout default
            attribute nodick null
            attribute dickin if_not 'cumafter'

        attribute condom null
        group condom auto if_all ["mike", "condom"]

        attribute cum null
        group cum auto if_any "cum" if_not ["cumafter", "condom"]

        always:
            if_all ["cum", "condom", "dickout"]
            "sasha_bj_cum_dickout_condom"

        attribute cumafter null
        group cumafter auto if_any "cumafter" if_not "condom"

        always:
            if_all ["cumafter", "condom", "dickout"]
            "sasha_bj_cum_dickout_condom"

        attribute handmove null
        group handmove auto if_any "handmove"

        attribute mike

    layeredimage sasha stand:
        attribute_function Pickers([PregnancyPicker, PubesPicker, CollarPicker, HaircutPicker, PiercingsPicker, DickPicker, MCCGPicker], npc=sasha)

        attribute insert null

        attribute nobg null

        attribute mc_casual null

        group sashaexp auto:
            attribute normal null default
            attribute pleasure null
            attribute ahegao null


        group bg auto if_not ["nobg"]:
            attribute bedroom1 default




        always:
            if_any ["bedroom1", "bedroom2"] if_not ["nobg"]
            "sasha_stand_mirror_bodies"

        group multiple auto variant mirror when (bedroom1 or bedroom2) and not nobg

        group mirror_exp auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]

        group mirror_haircuts auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]
        group mirror_wig auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]

        group mirror_acc_head auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]
        group mirror_acc_head auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]

        group multiple auto variant mirror_piercings when (bedroom1 or bedroom2) and not nobg
        group multiple auto variant mirror_piercings_noboobjob when (bedroom1 or bedroom2) and not (boobjob or nobg)
        group multiple auto variant mirror_piercings_boobjob when boobjob and (bedroom1 or bedroom2) and not nobg

        group mirror_outfit auto variant "noboobjob" if_not ["boobjob", "pregnant", "nobg"] if_any ["bedroom1", "bedroom2"]
        group mirror_outfit auto variant "noboobjob_pregnant" if_not ["boobjob", "nobg"] if_all ["pregnant"] if_any ["bedroom1", "bedroom2"]
        group mirror_outfit auto variant "boobjob" if_all ["boobjob"] if_not ["pregnant", "nobg"] if_any ["bedroom1", "bedroom2"]
        group mirror_outfit auto variant "boobjob_pregnant" if_all ["boobjob", "pregnant"] if_any ["bedroom1", "bedroom2"]

        group mirror_bot auto if_not ["pregnant", "nobg"] if_any ["bedroom1", "bedroom2"]
        group mirror_bot auto variant "pregnant" if_all ["pregnant"] if_any ["bedroom1", "bedroom2"] if_not ["nobg"]
        group multiple auto variant mirror_top_noboobjob when (bedroom1 or bedroom2) and not (boobjob or nobg)
        group mirror_top auto variant "boobjob" if_all ["boobjob"] if_any ["bedroom1", "bedroom2"] if_not ["nobg"]

        group mirror_stocking auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]

        group mirror_collars auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]

        attribute cumshot null
        always:
            if_any ["bedroom1", "bedroom2"]
            if_all "cumshot"
            if_not ["nobg"]
            "sasha_stand_mirror_cumshot"

        group mirror_fg auto if_any ["bedroom1", "bedroom2"] if_not ["nobg"]


        always:
            "sasha_stand_main_sasha"

        group multiple auto variant main

        group main_haircuts auto
        group main_wig auto

        group main_acc_head auto
        group main_acc_head auto

        group multiple auto variant main_piercings
        group main_piercings auto variant "noboobjob" if_not ["boobjob"]
        group main_piercings auto variant "boobjob" if_all ["boobjob"]

        group main_outfit auto variant "noboobjob" if_not ["boobjob", "pregnant"]
        group main_outfit auto variant "noboobjob_pregnant" if_not ["boobjob"] if_all ["pregnant"]
        group main_outfit auto variant "boobjob" if_all ["boobjob"] if_not ["pregnant"]
        group main_outfit auto variant "boobjob_pregnant" if_all ["boobjob", "pregnant"]

        group main_top auto variant "noboobjob" if_not ["boobjob"]
        group main_top auto variant "boobjob" if_all ["boobjob"]

        group main_bot auto if_not ["pregnant"]
        group main_bot auto variant "pregnant" if_all ["pregnant"]

        group main_stocking auto

        group main_collars auto

        group main_dick auto

        attribute beads null
        group main_beads auto if_any "beads"
        attribute condom null
        group main_condom auto if_any "condom"

        group main_dick_out auto if_not ["vaginal", "anal"]

        group main_condom_out auto if_not ["vaginal", "anal"] if_any "condom"

        attribute cum null
        group main_condomcum auto if_all ["condom", "cum"] if_not ["vaginal", "anal"]

        group main_cumshot auto if_any "cumshot"

        attribute creampie null
        group main_creampie auto if_any "creampie"

        group main_cum auto if_all ["cum"]





        group multiple auto variant main_fx


        always:
            if_all "insert"
            if_any ["pub", "stage", "nobg"]
            "sasha_stand_insert_bg"

        always:
            if_all "insert"
            if_any ["pub", "stage", "nobg"]
            "sasha_stand_insert_sasha"

        group multiple auto variant insert_collars when insert and (pub or stage or nobg)
        group multiple auto variant insert_haircuts when insert and (pub or stage or nobg)
        group multiple auto variant insert_piercings when insert and (pub or stage or nobg)

        group multiple auto variant insert_exp when insert and (pub or stage or nobg)


        group fx auto

    layeredimage sasha missionary:
        attribute_function Pickers([DickPicker, PregnancyPicker, PubesPicker, CollarPicker, HaircutPicker, PiercingsPicker, OutfitPicker], npc=sasha)
        attribute nomc null
        always:
            "sasha_missionary_bg"

        always:
            "sasha_missionary_body"

        group multiple auto variant body
        group multiple:
            attribute leash if_all ["collar", "leash"]
            attribute nohaircut null


        group dick auto if_any ["mike"]

        attribute condom null
        group condom auto if_any "condom"


        attribute pubes



        group bot auto variant "fuck" if_any ["anal", "vaginal"] if_not "pregnant"
        group bot auto variant "fuck_pregnant" if_any ["anal", "vaginal"] if_all "pregnant"
        group bot auto variant "normal" if_not ["anal", "vaginal", "pregnant"]
        group bot auto variant "normal_pregnant" if_not ["anal", "vaginal"] if_all "pregnant"


        group outfit auto:
            attribute naked null default
            attribute rope if_not "pregnant"

        group tits auto:
            attribute noboobjob default
            attribute boobjob

        group top auto variant "boobjob" if_any "boobjob"
        group top auto variant "noboobjob" if_not "boobjob"


        group exp auto:
            attribute sashanormal default


        group multiple auto variant piercings
        group multiple:
            attribute tongue null
        group piercings auto variant "boobjob" if_any "boobjob"
        group piercings auto variant "noboobjob" if_not "boobjob"
        group piercings auto variant "rope" if_not "boobjob" if_any "rope"


        group dick_out auto if_not ["anal", "vaginal"] if_all ["mike"]
        group condom_out auto if_any "condom" if_not ["anal", "vaginal"] if_all ["mike"]


        group bodies auto:
            attribute nomc null default


        if bree.is_visibly_pregnant:
            if_any "bree"
            "sasha_missionary_breepregnant"


        if bree.is_collared:
            if_all ["bree", "leash"]
            "sasha_missionary_breeleash"


        group breeexp if_any "bree":
            attribute breenormal default
        attribute blush:
            if_any "bree"
            "sasha_missionary_blush"

        attribute beads null
        group bree_beads auto if_any "beads"


        group fx auto


        attribute creampie null
        group creampie auto if_all "creampie"

        attribute cum null
        group cumshot auto if_all "cum" if_not ["anal", "vaginal", "condom"]
        group condomcum auto if_all ["cum", "condom"] if_not ["anal", "vaginal"]


        attribute speed:
            "sasha_missionary_speed"

    layeredimage sasha doggy:
        attribute_function Pickers([PiercingsPicker, CollarPicker, HaircutPicker, PubesPicker, OutfitPicker, DickPicker], npc=sasha)

        group bg auto:
            attribute bedroom1 default

        always:
            "sasha_doggy_sasha"

        group multiple auto variant sasha
        group multiple:
            attribute nohaircut null

        attribute boobjob

        attribute mouthbeads null
        group exp auto if_not 'mouthbeads':
            attribute waiting default

        group exp auto variant "beads" if_any 'mouthbeads':
            attribute waiting default

        group outfit auto if_not ["boobjob"]:
            attribute naked null default
        group outfit auto variant "bb" if_any ["boobjob"]:
            attribute naked null default


        group multiple auto variant piercings
        group multiple auto variant piercings_boobjob when boobjob
        group multiple auto variant piercings_noboobjob when not boobjob

        group beads auto if_not "vaginal":
            attribute nobeads null default

        group dick auto if_all "mike" if_any ["anal", "vaginal"]

        group dick auto variant "out" if_all "mike" if_not ["anal", "vaginal"]

        always:
            if_any "mike"
            "sasha_doggy_mikepubes"

        attribute cum null
        group cum auto if_any "cum" if_not ["condom", "cumafter"]

        attribute condom null
        group condom auto if_all ["mike", "condom"] if_any ["anal", "vaginal"] if_not ["cumafter", "cumshot", "cum"]
        group condom auto variant "out" if_all ["mike", "condom"] if_not ["anal", "vaginal", "cumafter", "cumshot", "cum"]

        attribute cumshot null
        group cumshot auto if_any "cumshot" if_not ["condom", "anal", "vaginal"]
        group condomcum auto if_all "condom" if_any ["cumshot", "cum"] if_not ["anal", "vaginal"]

        group beads auto if_any "vaginal":
            attribute nobeads null default

        attribute mike

        attribute cumafter null
        group cumafter auto if_any "cumafter" if_not "condom":
            attribute vaginal null

        attribute hand null
        group hand auto:
            attribute nohand null default

    layeredimage sasha tittyfuck:
        attribute_function Pickers([PiercingsPicker, CollarPicker, HaircutPicker, DickPicker], npc=sasha)


        group bg auto:
            attribute bedroom1 default


        always "sasha_tittyfuck_bodies"


        group head auto:
            attribute normal default


        attribute haircut null
        group haircut auto if_any ["haircut"]


        attribute collar null
        group collar auto if_any ["collar"]


        group mouth if_any ["normal"]:
            attribute mouthopen
            attribute mouthclosed null default
        group eyes if_any ["normal"]:
            attribute eyesopen null default
            attribute eyesclosed


        attribute facecum if_any ["normal"]


        group dick auto variant "normal" if_any ["normal"]
        group dick auto variant "blow" if_any ["blow"]


        attribute cum null
        group cum auto variant "normal" if_all ["normal", "cum"]
        group cum auto variant "blow" if_all ["blow", "cum"]


        group bbfg auto
        attribute blow


        group multiple auto variant piercings
        group multiple auto variant piercings_mouthopen when normal and mouthopen
        group multiple auto variant piercings_normal when normal
        group multiple auto variant piercings_blow when blow

    layeredimage sasha showersex:
        attribute_function Pickers([PregnancyPicker, HaircutPicker, PiercingsPicker], npc=sasha)
        always:
            "sasha_showersex_bg"
        always:
            "sasha_showersex_body"

        attribute pregnant
        attribute boobjob

        group haircuts auto

        group multiple auto variant piercings
        group multiple:
            attribute lips null
            attribute nose null
        group piercings auto variant "boobjob" if_any "boobjob"
        group piercings auto variant "noboobjob" if_not "boobjob"

        always:
            "sasha_showersex_arm"
        always:
            "sasha_showersex_man"
        always:
            "sasha_showersex_wet"

    layeredimage sasha foreplay:
        attribute_function Pickers([CollarPicker, PregnancyPicker, HaircutPicker, PiercingsPicker, PubesPicker, OutfitPicker], npc=sasha)

        attribute nobg null
        group bg auto if_not["nobg"]:
            attribute bedroom default

        always:
            "sasha_foreplay_body"

        attribute collar

        attribute pubes

        group dick auto:
            attribute down default

        group exp auto:
            attribute normal default

        attribute pregnant
        attribute boobjob
        attribute haircut
        attribute nohaircut null

        group multiple auto variant piercings
        group multiple:
            attribute lips null
            attribute tongue null

        group piercings auto variant "boobjob" if_any "boobjob"
        group piercings auto variant "noboobjob" if_not "boobjob"

        group piercings auto variant "lips" if_any "lips"
        group piercings auto variant "tongue" if_any "tongue"

        attribute boxer:
            "sasha_foreplay_boxer"

        group outfit:
            attribute underwear null
            attribute swimsuit null
            attribute rope null
            attribute naked null

        group outfit auto if_not ["pregnant", "boobjob"]
        group outfit auto variant "pregnant" if_all ["pregnant"] if_not ["boobjob"]
        group outfit auto variant "boobjob" if_not "pregnant" if_all "boobjob"
        group outfit auto variant "boobjob_pregnant" if_all ["pregnant", "boobjob"]

        group multiple auto variant acc

        attribute collar

        group multiple auto variant fx

        group fg auto if_not ["nobg"]

    layeredimage sasha mast:
        attribute_function Pickers([PregnancyPicker, HaircutPicker, PiercingsPicker], npc=sasha)
        always:
            "sasha_mast_bg"
        always:
            "sasha_mast_body"

        group haircuts auto

        always:
            "sasha_mast_line"
        always:
            "sasha_mast_toys"

        attribute pregnant
        attribute boobjob

        group multiple auto variant piercings
        group piercings auto variant "boobjob" if_any "boobjob"
        group piercings auto variant "noboobjob" if_not "boobjob"

        always:
            if_not "pregnant"
            "sasha_mast_pussy"

        always:
            if_all "pregnant"
            "sasha_mast_pussy_preg"

        group left auto:
            attribute normal default

    layeredimage sasha rimjob:
        attribute_function Pickers([PiercingsPicker, HaircutPicker, DickPicker], npc=sasha)


        always "sasha_rimjob_bg"


        always "sasha_rimjob_bodies"


        attribute haircut


        group multiple auto variant piercings


        group dick auto


        attribute cum null
        group cum auto if_any ["cum"]

    layeredimage sasha handjob:
        attribute_function Pickers([PiercingsPicker, HaircutPicker, DickPicker, PregnancyPicker], npc=sasha)


        always "sasha_handjob_bg"
        always "sasha_handjob_bodies"


        attribute pregnant


        attribute boobjob


        group multiple auto variant piercings
        group multiple auto variant piercings_bb when bb


        attribute haircut
        attribute nohaircut


        group dick auto


        attribute cum null
        group cum auto if_any ["cum"]


        always "sasha_handjob_sashahand"


        attribute speed

    layeredimage sasha foot:
        attribute_function Pickers([PregnancyPicker, CollarPicker, HaircutPicker, PiercingsPicker, OutfitPicker], npc=sasha)

        always "sasha_foot_bg"

        always "sasha_foot_mike"

        group sasha auto

        group boobjob auto if_any ["boobjob"]

        group pregnant auto if_any ["pregnant"]

        attribute nohaircut

        attribute collar

        group multiple auto variant piercings
        group multiple auto variant piercings_notsleep when not sleep
        group multiple auto variant piercings_naked when naked
        group multiple auto variant piercings_naked_bb when naked and boobjob
        group multiple auto variant piercings_naked_notbb when naked and not boobjob

        group feet auto:
            attribute massage default

        attribute cum if_any ["footjob"]

        group mikeexp auto:
            attribute blush default

    layeredimage sasha bj2:
        attribute_function Pickers([CollarPicker, HaircutPicker, OutfitPicker], npc=sasha)

        attribute boobjob null
        attribute noboobjob null

        group bg auto:
            attribute bedroom1 default

        always:
            "sasha_bj2_body"

        attribute naked null
        group outfit auto if_not "naked"

        attribute collar

        group haircuts auto

        group eyes auto:
            attribute opened default
        group mouth auto:
            if_not ["suck","lick"]
            attribute smile default
        group man auto:
            attribute mike default
        group posi auto if_not "scottie":
            attribute dick default
        group posi auto variant "scottie" if_any "scottie":
            attribute dick default
        attribute cum null
        group cum auto if_any "cum"

    layeredimage sasha bass attack:
        attribute_function Pickers([PregnancyPicker, CollarPicker, HaircutPicker, PiercingsPicker, OutfitPicker], npc=sasha)

        always "sasha_bass_attack_sasha"
        attribute nohaircut
        attribute pregnant
        attribute boobjob
        group multiple auto variant piercings
        attribute naked null
        group outfit auto if_not ["naked"]:
            attribute sleep default
        group outfit auto variant "pregnant" if_any ["pregnant"] if_not ["naked"]
        group outfit auto variant "boobjob" if_any ["boobjob"] if_not ["naked"]
        attribute collar

    layeredimage sasha cowgirl:
        attribute_function Pickers([PiercingsPicker, PregnancyPicker, CollarPicker, HaircutPicker, PubesPicker, OutfitPicker], npc=sasha)

        attribute cum null

        group bg auto:
            attribute bedroom default

        always:
            "sasha_cowgirl_body"

        group haircuts auto

        group exp auto:
            attribute normal default

        attribute collar

        attribute boobjob

        group fuck auto:
            attribute vaginal default

        attribute condom:
            if_any "vaginal"
            "sasha_cowgirl_condom"

        group cum auto:
            if_not "condom" 
            if_any "cum"

        attribute pregnant

        group multiple auto variant piercings
        group piercings auto variant "boobjob" if_any "boobjob"
        group piercings auto variant "noboobjob" if_not "boobjob"

        group outfit auto if_not "boobjob":
            attribute naked null default
        group outfit auto variant "bb" if_any "boobjob":
            attribute naked null default

        attribute hands if_not "boobjob":
            "sasha_cowgirl_hands"
        attribute hands if_all ["boobjob"]:
            "sasha_cowgirl_hands_bb"

    layeredimage sasha restroom sex:
        attribute_function Pickers([PiercingsPicker, PregnancyPicker, CollarPicker, HaircutPicker, PubesPicker, OutfitPicker], npc=sasha)
        always:
            "sasha_restroom_sex_bg"

        always:
            "sasha_restroom_sex_sasha"

        always:
            "sasha_restroom_sex_mike"

        attribute nohaircut
        attribute collar
        attribute pregnant

        group multiple auto variant outfit
        group multiple auto variant outfit_pregnant when pregnant
        attribute boobjob
        group multiple auto variant outfit_bb when boobjob

        group multiple auto variant piercings
        group multiple auto variant piercings_bb when boobjob and not (casual or sexydate)
        group multiple auto variant piercings_nobb when not (boobjob or casual or sexydate)

        group fx auto

    layeredimage sasha cunnilingus:
        attribute_function Pickers([PiercingsPicker, PregnancyPicker, CollarPicker, HaircutPicker, PubesPicker, MCGenderPicker], npc=sasha)
        attribute shake null
        attribute vibrate null
        attribute nomc null
        attribute notongue null
        attribute nohaircut null
        attribute noboobjob null


        group bg auto:
            attribute bedroom default

        always:
            "sasha_cunnilingus_body_sasha"

        attribute boobjob

        attribute haircut

        group sasha_fx auto

        group exp auto:
            attribute normal default

        attribute pubes

        attribute pregnant

        attribute collar

        group multiple auto variant piercings

        group multiple auto variant piercings_bb when boobjob
        group multiple auto variant piercings_nobb when not boobjob

        group finger_left auto variant "mikemc" if_all ["dildopussy", "fingerass", "mikemc"]
        group finger_left auto variant "breemc" if_all ["dildopussy", "fingerass", "breemc"]

        group tongue auto variant "mikemc" if_any "mikemc"
        group tongue auto variant "breemc" if_any "breemc"

        group mcbody auto variant "still" if_not ["up", "middle", "down", "notongue", "nomc"]
        group mcbody auto variant "lick" if_any ["up", "middle", "down", "notongue"] if_not "nomc"

        group sasha_hands auto variant "bb" if_all "boobjob" if_any ["up", "middle", "down"]
        group sasha_hands auto variant "nobb" if_not "boobjob" if_any ["up", "middle", "down"]

        always:
            if_not ["dildopussy"]
            if_all ["fingerass", "mikemc"]
            "sasha_cunnilingus_finger_mikemc_fingerass"

        group dildo auto variant "mikemc" if_any "mikemc"
        group dildo auto variant "breemc" if_any "breemc"

        group multiple auto variant fx_shake when shake
        group multiple auto variant fx_vibrate when vibrate

    layeredimage unpack sasha:
        attribute_function Pickers([OutfitPicker, MCCGPicker], npc=sasha)

        group dicks auto:
            attribute mc_small null
            attribute mc_medium null
            attribute mc_small null


        always:
            "unpack_sasha_bg"

        always:
            "unpack_sasha_body"

        group bodies auto

        attribute mc_nohaircut null
        attribute mc_haircut

        group exp_sasha auto:
            attribute normal default

        group exp auto variant "mikemc" if_any "mikemc":
            attribute mikenormal default

        group eyes auto variant "breemc" if_any "breemc":
            attribute down default
        group mouth auto variant "breemc" if_any "breemc":
            attribute smile default


        group outfit auto
        group outfit auto variant "breemc" if_any "breemc"
        group outfit auto variant "mikemc" if_any "mikemc":
            attribute mc_casual null

        group hand_position auto:
            attribute search null default
            attribute shown null

        group toys auto:
            attribute vibrator null default
            attribute dildo null

        group hand_mikemc auto if_any "mikemc"
        group toy auto variant "mikemc" if_all ["mikemc", "shown"]

        group hand auto variant "breemc" if_any "breemc"
        group hand auto variant "breemc_shown" if_all ["breemc", "shown"]
        group sleeve_breemc auto variant "shown" if_all ["breemc", "shown"]
        group sleeve_breemc auto variant "search" if_all ["breemc", "search"]

        group multiple auto variant fx_breemc when breemc
        group multiple auto variant fx_mikemc when mikemc

    layeredimage bass training:
        attribute_function Pickers([HaircutPicker, PiercingsPicker, OutfitPicker, CollarPicker], npc=sasha)

        always "bass_training_sasha"
        attribute collar
        attribute haircut
        group multiple auto variant piercings
        group outfit auto:
            attribute casual default
        group exp auto:
            attribute opened default
        always "bass_training_hairdetails"

    layeredimage sasha thumb:
        attribute_function Pickers([HaircutPicker, OutfitPicker, PiercingsPicker], npc=sasha)

        attribute nohaircut null

        always:
            "sasha_thumb_bg"

        always:
            "sasha_thumb_body"

        attribute boobjob

        group exp auto:
            attribute normal default

        group top auto if_not "boobjob":
            attribute naked null
        group top auto variant "bb" if_any "boobjob":
            attribute naked null
        group bot auto:
            attribute naked null

        attribute haircut

        group po auto:
            attribute out default

        group multiple auto variant piercings

        always:
            "sasha_thumb_fg"

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
