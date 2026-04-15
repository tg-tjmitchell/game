init 1:
    layeredimage metal harem doggy:
        attribute_function MultiPickers([MCCGPicker, HaircutPicker, PiercingsPicker, CollarPicker], npcs=[sasha, scottie])

        attribute sasha null
        attribute nosasha null
        attribute scottie null
        attribute noscottie null

        group strapon auto:
            attribute strapvaginal null default
            attribute strapanal null

        always "metal_harem_doggy_bg"
        always "metal_harem_doggy_shade"


        attribute breemc
        attribute mc_pregnant

        attribute mc_pubes null

        group mchaircuts auto

        group multiple auto variant mcpiercings
        group multiple:
            attribute mc_ears null

        group mceyebrow auto:
            attribute mcflat default

        attribute mc_squirt if_all ["sashaback", "vaginal"]



        group position_front auto:
            attribute sashafront null
            attribute scottiefront null

        group position_back auto:
            attribute sashaback null
            attribute scottieback null


        group sasha_position auto if_not "nosasha":
            attribute sashaback default
            attribute sashafront

        group collars auto variant "back" if_any "sashaback" if_not "nosasha"

        group boobjobs auto variant "back" if_any "sashaback" if_not "nosasha"
        group boobjobs auto variant "front" if_any "sashafront" if_not "nosasha"
        attribute sasha_noboobjob null

        attribute sasha_pubes null

        group haircuts auto variant "back" if_any "sashaback" if_not "nosasha"
        group haircuts auto variant "front" if_any "sashafront" if_not "nosasha"

        group sasha_mouth auto:
            attribute sashaclosed null default
            attribute sashaopened null
            attribute sashapleasure null

        group mouth auto variant "back" if_any "sashaback" if_not "nosasha"
        group mouth auto variant "front" if_any "sashafront" if_not "nosasha"

        group sasha_eyebrow auto:
            attribute sashaflat null default
            attribute sashacute null
            attribute sashacurved null

        group eyebrow auto variant "back" if_any "sashaback" if_not "nosasha"
        group eyebrow auto variant "front" if_any "sashafront" if_not "nosasha"

        group multiple auto variant null_piercings
        group multiple:
            attribute sasha_clit null
            attribute sasha_lips null
            attribute sasha_navel null
            attribute sasha_tongue null

        group multiple auto variant piercings_back when sashaback and not nosasha
        group piercings_boobjob auto variant "back" if_all ["sashaback", "sasha_boobjob"] if_not "nosasha"
        group piercings_noboobjob auto variant "back" if_all ["sashaback", "sasha_noboobjob"] if_not "nosasha"

        group multiple auto variant piercings_front when sashafront and not nosasha
        group piercings_boobjob auto variant "front" if_all ["sashafront", "sasha_boobjob"] if_not "nosasha"
        group piercings_noboobjob auto variant "front" if_all ["sashafront", "sasha_noboobjob"] if_not "nosasha"

        always "metal_harem_doggy_belt" if_any "sashaback" if_not "nosasha"
        group strapon auto if_any "sashaback" if_not "nosasha"



        group scottie_position auto if_not "noscottie":
            attribute scottiefront default
            attribute scottieback

        group multiple auto variant scottie_piercings
        group multiple:
            attribute scottie_dick null
            attribute scottie_navel null
            attribute scottie_nipples null
            attribute scottie_nose null
            attribute scottie_tongue null

        attribute scottie_nohaircut null

        group dick auto if_any "scottieback" if_not "noscottie"

        attribute creampie null
        group creampie auto if_any "creampie" if_not "noscottie"
        attribute cumdrip if_any "scottiefront"

        attribute vibrator
        attribute dildo

    layeredimage metal harem reverse cowgirl:
        attribute_function MultiPickers([MCCGPicker, HaircutPicker, PiercingsPicker], npcs=[sasha])

        attribute breemc null
        attribute sasha null

        attribute mc_casual null

        attribute mc_haircut null
        attribute mc_nohaircut null

        attribute sasha_haircut null
        attribute sasha_nohaircut null

        attribute sasha_boobjob null
        attribute sasha_noboobjob null

        always "metal_harem_reverse_cowgirl_bg"

        always "metal_harem_reverse_cowgirl_bodies"

        attribute mc_pregnant
        attribute mc_pubes

        attribute creampie null
        group multiple auto variant creampies when creampie

        group multiple auto variant piercings
        group multiple:
            attribute mc_ears null
            attribute mc_lips null
            attribute mc_tongue null
            attribute sasha_ears null

        group exp auto:
            attribute normal null default
            attribute pleasure null
            attribute ahegao null

        group mouth auto
        group eyes auto if_not "blindfold"

        group eyebrow auto:
            attribute flat default

        attribute blindfold

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
