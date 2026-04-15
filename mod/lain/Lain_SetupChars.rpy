python early:
    class GalleryCharacter():
        def __init__(self):
            self.boobjob = False
            self.collared = False
            self.haircut = False
            self.pregnant = False
            self.pubes = False
            
            self.piercing_clit = False
            self.piercing_lips = False
            self.piercing_ears = False
            self.piercing_eyebrow = False
            self.piercing_navel = False
            self.piercing_nipples = False
            self.piercing_nose = False
            self.piercing_tongue = False
            
            self.sex_slave = False
            self.had_sex = False
            self.likes_cum = False
            self.birth_control = False

        def __eq__(self, other):
            """Declare the equality operator for two GalleryCharacter objects."""

            # First, check if the other object is a GalleryCharacter object
            if isinstance(other, GalleryCharacter):

                # Check if all their attributes are the same
                return (self.boobjob == other.boobjob
                    and self.collared == other.collared
                    and self.haircut == other.haircut
                    and self.pregnant == other.pregnant
                    and self.pubes == other.pubes
            
                    and self.piercing_clit == other.piercing_clit
                    and self.piercing_lips == other.piercing_lips
                    and self.piercing_ears  == other.piercing_ears
                    and self.piercing_eyebrow == other.piercing_eyebrow
                    and self.piercing_navel == other.piercing_navel
                    and self.piercing_nipples == other.piercing_nipples
                    and self.piercing_nose == other.piercing_nose
                    and self.piercing_tongue == other.piercing_tongue
            
                    and self.sex_slave == other.sex_slave
                    and self.had_sex == other.had_sex
                    and self.likes_cum == other.likes_cum
                    and self.birth_control == other.birth_control)

            # If not, they can't possibly be the same
            else:
                return False

        def __ne__(self, other):
            """The result of != is the opposite of =="""
            return not self.__eq__(other)

init -1 python:
    if not persistent.gal_aletta:
        persistent.gal_aletta = GalleryCharacter()
    if not persistent.gal_alexis:
        persistent.gal_alexis = GalleryCharacter()
    if not persistent.gal_anna:
        persistent.gal_anna = GalleryCharacter()
    if not persistent.gal_audrey:
        persistent.gal_audrey = GalleryCharacter()
    if not persistent.gal_bree:
        persistent.gal_bree = GalleryCharacter()
    if not persistent.gal_cassidy:
        persistent.gal_cassidy = GalleryCharacter()
    if not persistent.gal_hanna:
        persistent.gal_hanna = GalleryCharacter()

    if not persistent.gal_sasha:
        persistent.gal_sasha = GalleryCharacter()
    if not persistent.gal_amy:
        persistent.gal_amy = GalleryCharacter()
    if not persistent.gal_angela:
        persistent.gal_angela = GalleryCharacter()
    if not persistent.gal_ayesha:
        persistent.gal_ayesha = GalleryCharacter()
    if not persistent.gal_camila:
        persistent.gal_camila = GalleryCharacter()
    if not persistent.gal_cherie:
        persistent.gal_cherie = GalleryCharacter()
    if not persistent.gal_emma:
        persistent.gal_emma = GalleryCharacter()
    if not persistent.gal_harmony:
        persistent.gal_harmony = GalleryCharacter()
    if not persistent.gal_kat:
        persistent.gal_kat = GalleryCharacter()
    if not persistent.gal_kleio:
        persistent.gal_kleio = GalleryCharacter()
    if not persistent.gal_kylie:
        persistent.gal_kylie = GalleryCharacter()
    if not persistent.gal_lavish:
        persistent.gal_lavish = GalleryCharacter()
    if not persistent.gal_lexi:
        persistent.gal_lexi = GalleryCharacter()
    if not persistent.gal_minami:
        persistent.gal_minami = GalleryCharacter()
    if not persistent.gal_morgan:
        persistent.gal_morgan = GalleryCharacter()
    if not persistent.gal_palla:
        persistent.gal_palla = GalleryCharacter()
    if not persistent.gal_reona:
        persistent.gal_reona = GalleryCharacter()
    if not persistent.gal_samanth:
        persistent.gal_samantha = GalleryCharacter()
    if not persistent.gal_shiori:
        persistent.gal_shiori = GalleryCharacter()

label gal_aletta_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_aletta
    show aletta naked
    call screen setup_aletta
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_aletta:
    python:
        if persistent.gal_aletta.collared:
            aletta.sub.max = 999
            aletta.sub.val = 999
            aletta.collared = True
        if persistent.gal_aletta.pregnant:
            aletta.set_counter("pregnant", 9)
            aletta.pregnant = True
        if persistent.gal_aletta.pubes:
            aletta.set_flag("pubes", True)

        if persistent.gal_aletta.piercing_clit:
            aletta.piercings.clit.pierced = True
        if persistent.gal_aletta.piercing_ears:
            aletta.piercings.ears.pierced = True
        if persistent.gal_aletta.piercing_eyebrow:
            aletta.piercings.eyebrow.pierced = True
        if persistent.gal_aletta.piercing_lips:
            aletta.piercings.lips.pierced = True
        if persistent.gal_aletta.piercing_navel:
            aletta.piercings.navel.pierced = True
        if persistent.gal_aletta.piercing_nipples:
            aletta.piercings.nipples.pierced = True
        if persistent.gal_aletta.piercing_nose:
            aletta.piercings.nose.pierced = True
        if persistent.gal_aletta.piercing_tongue:
            aletta.piercings.tongue.pierced = True

        if persistent.gal_aletta.had_sex:
            aletta.set_flag("sex", 999, "permanent", "+")
        if persistent.gal_aletta.likes_cum:
            aletta.love.max = 999
            aletta.love.val = 999
        if persistent.gal_aletta.birth_control:
            aletta.set_flag("pill", True)
    return

screen setup_aletta():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_aletta.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_aletta.collared", False), SetVariable("aletta.sub.max", 0), SetVariable("aletta.sub.val", 0), SetVariable("aletta.collared", False), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_aletta.collared", True), SetVariable("aletta.sub.max", 999), SetVariable("aletta.sub.val", 999), SetVariable("aletta.collared", True), Function(renpy.show, "aletta naked")]

        if persistent.gal_aletta.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_aletta.pregnant", False), Function(aletta.unpreg), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_aletta.pregnant", True), Function(aletta.set_counter, "pregnant", 9), SetVariable("aletta.pregnant", True), Function(renpy.show, "aletta naked")]

        if persistent.gal_aletta.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_aletta.pubes", False), Function(aletta.set_flag, "pubes", False), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_aletta.pubes", True), Function(aletta.set_flag, "pubes", True), Function(renpy.show, "aletta naked")]

        null height 30

        if persistent.gal_aletta.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_aletta.piercing_clit", False), SetVariable("aletta.piercings.clit.pierced", False), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_aletta.piercing_clit", True), SetVariable("aletta.piercings.clit.pierced", True), Function(renpy.show, "aletta naked")]

        if persistent.gal_aletta.piercing_lips:
            textbutton "Piercing - Lips: ON" action [SetVariable("persistent.gal_aletta.piercing_lips", False), SetVariable("aletta.piercings.lips.pierced", False), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Piercing - Lips: OFF" action [SetVariable("persistent.gal_aletta.piercing_lips", True), SetVariable("aletta.piercings.lips.pierced", True), Function(renpy.show, "aletta naked")]

        if persistent.gal_aletta.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_aletta.piercing_navel", False), SetVariable("aletta.piercings.navel.pierced", False), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_aletta.piercing_navel", True), SetVariable("aletta.piercings.navel.pierced", True), Function(renpy.show, "aletta naked")]

        if persistent.gal_aletta.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_aletta.piercing_nipples", False), SetVariable("aletta.piercings.nipples.pierced", False), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_aletta.piercing_nipples", True), SetVariable("aletta.piercings.nipples.pierced", True), Function(renpy.show, "aletta naked")]

        if persistent.gal_aletta.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_aletta.piercing_nose", False), SetVariable("aletta.piercings.nose.pierced", False), Function(renpy.show, "aletta naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_aletta.piercing_nose", True), SetVariable("aletta.piercings.nose.pierced", True), Function(renpy.show, "aletta naked")]

        null height 30

        if persistent.gal_aletta.had_sex:
            textbutton "Had sex: ON" action [SetVariable("persistent.gal_aletta.had_sex", False)]
        else:
            textbutton "Had sex: OFF" action [SetVariable("persistent.gal_aletta.had_sex", True)]

        if persistent.gal_aletta.likes_cum:
            textbutton "Likes cum inside: ON" action [SetVariable("persistent.gal_aletta.likes_cum", False)]
        else:
            textbutton "Likes cum inside: OFF" action [SetVariable("persistent.gal_aletta.likes_cum", True)]

        if persistent.gal_aletta.birth_control:
            textbutton "Using birth control: ON" action [SetVariable("persistent.gal_aletta.birth_control", False)]
        else:
            textbutton "Using birth control: OFF" action [SetVariable("persistent.gal_aletta.birth_control", True)]

label gal_alexis_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_alexis
    show alexis naked
    call screen setup_alexis
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_alexis:
    python:
        if persistent.gal_alexis.collared:
            alexis.sub.max = 999
            alexis.sub.val = 999
            alexis.collared = True
        if persistent.gal_alexis.pregnant:
            alexis.set_counter("pregnant", 9)
            alexis.pregnant = True
        if persistent.gal_alexis.pubes:
            alexis.set_flag("pubes", True)

        if persistent.gal_alexis.piercing_clit:
            alexis.piercings.clit.pierced = True
        if persistent.gal_alexis.piercing_ears:
            alexis.piercings.ears.pierced = True
        if persistent.gal_alexis.piercing_eyebrow:
            alexis.piercings.eyebrow.pierced = True
        if persistent.gal_alexis.piercing_lips:
            alexis.piercings.lips.pierced = True
        if persistent.gal_alexis.piercing_navel:
            alexis.piercings.navel.pierced = True
        if persistent.gal_alexis.piercing_nipples:
            alexis.piercings.nipples.pierced = True
        if persistent.gal_alexis.piercing_nose:
            alexis.piercings.nose.pierced = True
        if persistent.gal_alexis.piercing_tongue:
            alexis.piercings.tongue.pierced = True

        if persistent.gal_alexis.had_sex:
            alexis.set_flag("sex", 999, "permanent", "+")
        if persistent.gal_alexis.likes_cum:
            alexis.love.max = 999
            alexis.love.val = 999
        if persistent.gal_alexis.birth_control:
            alexis.set_flag("pill", True)
    return

screen setup_alexis():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance! by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_alexis.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_alexis.collared", False), SetVariable("alexis.sub.max", 0), SetVariable("alexis.sub.val", 0), SetVariable("alexis.collared", False), Function(renpy.show, "alexis naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_alexis.collared", True), SetVariable("alexis.sub.max", 999), SetVariable("alexis.sub.val", 999), SetVariable("alexis.collared", True), Function(renpy.show, "alexis naked")]

        if persistent.gal_alexis.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_alexis.pregnant", False), Function(alexis.unpreg), Function(renpy.show, "alexis naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_alexis.pregnant", True), Function(alexis.set_counter, "pregnant", 9), SetVariable("alexis.pregnant", True), Function(renpy.show, "alexis naked")]

        if persistent.gal_alexis.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_alexis.pubes", False), Function(alexis.set_flag, "pubes", False), Function(renpy.show, "alexis naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_alexis.pubes", True), Function(alexis.set_flag, "pubes", True), Function(renpy.show, "alexis naked")]

        null height 30

        if persistent.gal_alexis.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_alexis.piercing_clit", False), SetVariable("alexis.piercings.clit.pierced", False), Function(renpy.show, "alexis naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_alexis.piercing_clit", True), SetVariable("alexis.piercings.clit.pierced", True), Function(renpy.show, "alexis naked")]

        if persistent.gal_alexis.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_alexis.piercing_navel", False), SetVariable("alexis.piercings.navel.pierced", False), Function(renpy.show, "alexis naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_alexis.piercing_navel", True), SetVariable("alexis.piercings.navel.pierced", True), Function(renpy.show, "alexis naked")]

        if persistent.gal_alexis.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_alexis.piercing_nipples", False), SetVariable("alexis.piercings.nipples.pierced", False), Function(renpy.show, "alexis naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_alexis.piercing_nipples", True), SetVariable("alexis.piercings.nipples.pierced", True), Function(renpy.show, "alexis naked")]

        if persistent.gal_alexis.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_alexis.piercing_nose", False), SetVariable("alexis.piercings.nose.pierced", False), Function(renpy.show, "alexis naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_alexis.piercing_nose", True), SetVariable("alexis.piercings.nose.pierced", True), Function(renpy.show, "alexis naked")]

        null height 30

        if persistent.gal_alexis.had_sex:
            textbutton "Had sex: ON" action [SetVariable("persistent.gal_alexis.had_sex", False)]
        else:
            textbutton "Had sex: OFF" action [SetVariable("persistent.gal_alexis.had_sex", True)]

        if persistent.gal_alexis.likes_cum:
            textbutton "Likes cum inside: ON" action [SetVariable("persistent.gal_alexis.likes_cum", False)]
        else:
            textbutton "Likes cum inside: OFF" action [SetVariable("persistent.gal_alexis.likes_cum", True)]

        if persistent.gal_alexis.birth_control:
            textbutton "Using birth control: ON" action [SetVariable("persistent.gal_alexis.birth_control", False)]
        else:
            textbutton "Using birth control: OFF" action [SetVariable("persistent.gal_alexis.birth_control", True)]

label gal_anna_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_anna
    show anna naked
    call screen setup_anna
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_anna:
    python:
        if persistent.gal_anna.collared:
            anna.sub.max = 999
            anna.sub.val = 999
            anna.collared = True
        if persistent.gal_anna.pregnant:
            anna.set_counter("pregnant", 9)
            anna.pregnant = True
        if persistent.gal_anna.pubes:
            anna.set_flag("pubes", True)

        if persistent.gal_anna.piercing_clit:
            anna.piercings.clit.pierced = True
        if persistent.gal_anna.piercing_ears:
            anna.piercings.ears.pierced = True
        if persistent.gal_anna.piercing_eyebrow:
            anna.piercings.eyebrow.pierced = True
        if persistent.gal_anna.piercing_lips:
            anna.piercings.lips.pierced = True
        if persistent.gal_anna.piercing_navel:
            anna.piercings.navel.pierced = True
        if persistent.gal_anna.piercing_nipples:
            anna.piercings.nipples.pierced = True
        if persistent.gal_anna.piercing_nose:
            anna.piercings.nose.pierced = True
        if persistent.gal_anna.piercing_tongue:
            anna.piercings.tongue.pierced = True

        if persistent.gal_anna.had_sex:
            anna.set_flag("sex", 999, "permanent", "+")
        if persistent.gal_anna.likes_cum:
            anna.love.max = 999
            anna.love.val = 999
        if persistent.gal_anna.birth_control:
            anna.set_flag("pill", True)
    return

screen setup_anna():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_anna.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_anna.collared", False), SetVariable("anna.sub.max", 0), SetVariable("anna.sub.val", 0), SetVariable("anna.collared", False), Function(renpy.show, "anna naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_anna.collared", True), SetVariable("anna.sub.max", 999), SetVariable("anna.sub.val", 999), SetVariable("anna.collared", True), Function(renpy.show, "anna naked")]

        if persistent.gal_anna.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_anna.pregnant", False), Function(anna.unpreg), Function(renpy.show, "anna naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_anna.pregnant", True), Function(anna.set_counter, "pregnant", 9), SetVariable("anna.pregnant", True), Function(renpy.show, "anna naked")]

        null height 30

        if persistent.gal_anna.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_anna.piercing_clit", False), SetVariable("anna.piercings.clit.pierced", False), Function(renpy.show, "anna naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_anna.piercing_clit", True), SetVariable("anna.piercings.clit.pierced", True), Function(renpy.show, "anna naked")]

        if persistent.gal_anna.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_anna.piercing_navel", False), SetVariable("anna.piercings.navel.pierced", False), Function(renpy.show, "anna naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_anna.piercing_navel", True), SetVariable("anna.piercings.navel.pierced", True), Function(renpy.show, "anna naked")]

        if persistent.gal_anna.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_anna.piercing_nipples", False), SetVariable("anna.piercings.nipples.pierced", False), Function(renpy.show, "anna naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_anna.piercing_nipples", True), SetVariable("anna.piercings.nipples.pierced", True), Function(renpy.show, "anna naked")]

        if persistent.gal_anna.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_anna.piercing_nose", False), SetVariable("anna.piercings.nose.pierced", False), Function(renpy.show, "anna naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_anna.piercing_nose", True), SetVariable("anna.piercings.nose.pierced", True), Function(renpy.show, "anna naked")]

        if persistent.gal_anna.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_anna.piercing_tongue", False), SetVariable("anna.piercings.tongue.pierced", False), Function(renpy.show, "anna naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_anna.piercing_tongue", True), SetVariable("anna.piercings.tongue.pierced", True), Function(renpy.show, "anna naked")]

        null height 30


        if persistent.gal_anna.had_sex:
            textbutton "Had sex: ON" action [SetVariable("persistent.gal_anna.had_sex", False)]
        else:
            textbutton "Had sex: OFF" action [SetVariable("persistent.gal_anna.had_sex", True)]

        if persistent.gal_anna.likes_cum:
            textbutton "Likes cum inside: ON" action [SetVariable("persistent.gal_anna.likes_cum", False)]
        else:
            textbutton "Likes cum inside: OFF" action [SetVariable("persistent.gal_anna.likes_cum", True)]

        if persistent.gal_anna.birth_control:
            textbutton "Using birth control: ON" action [SetVariable("persistent.gal_anna.birth_control", False)]
        else:
            textbutton "Using birth control: OFF" action [SetVariable("persistent.gal_anna.birth_control", True)]

label gal_audrey_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_audrey
    show audrey naked
    call screen setup_audrey
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_audrey:
    python:
        if persistent.gal_audrey.collared:
            audrey.sub.max = 999
            audrey.sub.val = 999
            audrey.collared = True
        if persistent.gal_audrey.pregnant:
            audrey.set_counter("pregnant", 9)
            audrey.pregnant = True
        if persistent.gal_audrey.pubes:
            audrey.set_flag("pubes", True)

        if persistent.gal_audrey.piercing_clit:
            audrey.piercings.clit.pierced = True
        if persistent.gal_audrey.piercing_ears:
            audrey.piercings.ears.pierced = True
        if persistent.gal_audrey.piercing_eyebrow:
            audrey.piercings.eyebrow.pierced = True
        if persistent.gal_audrey.piercing_lips:
            audrey.piercings.lips.pierced = True
        if persistent.gal_audrey.piercing_navel:
            audrey.piercings.navel.pierced = True
        if persistent.gal_audrey.piercing_nipples:
            audrey.piercings.nipples.pierced = True
        if persistent.gal_audrey.piercing_nose:
            audrey.piercings.nose.pierced = True
        if persistent.gal_audrey.piercing_tongue:
            audrey.piercings.tongue.pierced = True

        if persistent.gal_audrey.had_sex:
            audrey.set_flag("sex", 999, "permanent", "+")
        if persistent.gal_audrey.likes_cum:
            audrey.love.max = 999
            audrey.love.val = 999
        if persistent.gal_audrey.birth_control:
            audrey.set_flag("pill", True)
    return

screen setup_audrey():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_audrey.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_audrey.collared", False), SetVariable("audrey.sub.max", 0), SetVariable("audrey.sub.val", 0), SetVariable("audrey.collared", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_audrey.collared", True), SetVariable("audrey.sub.max", 999), SetVariable("audrey.sub.val", 999), SetVariable("audrey.collared", True), Function(renpy.show, "audrey naked")]

        if persistent.gal_audrey.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_audrey.pregnant", False), Function(audrey.unpreg), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_audrey.pregnant", True), Function(audrey.set_counter, "pregnant", 9), SetVariable("audrey.pregnant", True), Function(renpy.show, "audrey naked")]

        if persistent.gal_audrey.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_audrey.pubes", False), Function(audrey.set_flag, "pubes", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_audrey.pubes", True), Function(audrey.set_flag, "pubes", True), Function(renpy.show, "audrey naked")]


        null height 25


        if persistent.gal_audrey.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_audrey.piercing_clit", False), SetVariable("audrey.piercings.clit.pierced", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_audrey.piercing_clit", True), SetVariable("audrey.piercings.clit.pierced", True), Function(renpy.show, "audrey naked")]

        if persistent.gal_audrey.piercing_ears:
            textbutton "Piercing - Ears: ON" action [SetVariable("persistent.gal_audrey.piercing_ears", False), SetVariable("audrey.piercings.ears.pierced", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Piercing - Ears: OFF" action [SetVariable("persistent.gal_audrey.piercing_ears", True), SetVariable("audrey.piercings.ears.pierced", True), Function(renpy.show, "audrey naked")]

        if persistent.gal_audrey.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_audrey.piercing_navel", False), SetVariable("audrey.piercings.navel.pierced", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_audrey.piercing_navel", True), SetVariable("audrey.piercings.navel.pierced", True), Function(renpy.show, "audrey naked")]

        if persistent.gal_audrey.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_audrey.piercing_nipples", False), SetVariable("audrey.piercings.nipples.pierced", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_audrey.piercing_nipples", True), SetVariable("audrey.piercings.nipples.pierced", True), Function(renpy.show, "audrey naked")]

        if persistent.gal_audrey.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_audrey.piercing_nose", False), SetVariable("audrey.piercings.nose.pierced", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_audrey.piercing_nose", True), SetVariable("audrey.piercings.nose.pierced", True), Function(renpy.show, "audrey naked")]

        if persistent.gal_audrey.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_audrey.piercing_tongue", False), SetVariable("audrey.piercings.tongue.pierced", False), Function(renpy.show, "audrey naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_audrey.piercing_tongue", True), SetVariable("audrey.piercings.tongue.pierced", True), Function(renpy.show, "audrey naked")]

        null height 25

        if persistent.gal_audrey.had_sex:
            textbutton "Had sex: ON" action [SetVariable("persistent.gal_audrey.had_sex", False)]
        else:
            textbutton "Had sex: OFF" action [SetVariable("persistent.gal_audrey.had_sex", True)]

        if persistent.gal_audrey.likes_cum:
            textbutton "Likes cum inside: ON" action [SetVariable("persistent.gal_audrey.likes_cum", False)]
        else:
            textbutton "Likes cum inside: OFF" action [SetVariable("persistent.gal_audrey.likes_cum", True)]

        if persistent.gal_audrey.birth_control:
            textbutton "Using birth control: ON" action [SetVariable("persistent.gal_audrey.birth_control", False)]
        else:
            textbutton "Using birth control: OFF" action [SetVariable("persistent.gal_audrey.birth_control", True)]

label gal_bree_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_bree
    show bree naked
    call screen setup_bree
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_bree:
    python:
        if persistent.gal_bree.collared:
            bree.sub.max = 999
            bree.sub.val = 999
            bree.collared = True
        if persistent.gal_bree.pregnant:
            bree.set_counter("pregnant", 9)
            bree.pregnant = True
        if persistent.gal_bree.pubes:
            bree.set_flag("pubes", True)

        if persistent.gal_bree.piercing_clit:
            bree.piercings.clit.pierced = True
        if persistent.gal_bree.piercing_ears:
            bree.piercings.ears.pierced = True
        if persistent.gal_bree.piercing_eyebrow:
            bree.piercings.eyebrow.pierced = True
        if persistent.gal_bree.piercing_lips:
            bree.piercings.lips.pierced = True
        if persistent.gal_bree.piercing_navel:
            bree.piercings.navel.pierced = True
        if persistent.gal_bree.piercing_nipples:
            bree.piercings.nipples.pierced = True
        if persistent.gal_bree.piercing_nose:
            bree.piercings.nose.pierced = True
        if persistent.gal_bree.piercing_tongue:
            bree.piercings.tongue.pierced = True

        if persistent.gal_bree.sex_slave:
            bree.status = "sex slave"
            bree.sub.max = 999
            bree.sub.val = 999
        if persistent.gal_bree.had_sex:
            bree.set_flag("sex", 999, "permanent", "+")
        if persistent.gal_bree.likes_cum:
            bree.love.max = 999
            bree.love.val = 999
        if persistent.gal_bree.birth_control:
            bree.set_flag("pill", True)
    return

screen setup_bree():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.1, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_bree.sex_slave:
            textbutton "Sex slave: ON" action [SetVariable("persistent.gal_bree.sex_slave", False)]
        else:
            textbutton "Sex slave: OFF" action [SetVariable("persistent.gal_bree.sex_slave", True)]

        if persistent.gal_bree.had_sex:
            textbutton "Had sex: ON" action [SetVariable("persistent.gal_bree.had_sex", False)]
        else:
            textbutton "Had sex: OFF" action [SetVariable("persistent.gal_bree.had_sex", True)]

        if persistent.gal_bree.likes_cum:
            textbutton "Likes cum inside: ON" action [SetVariable("persistent.gal_bree.likes_cum", False)]
        else:
            textbutton "Likes cum inside: OFF" action [SetVariable("persistent.gal_bree.likes_cum", True)]

        if persistent.gal_bree.birth_control:
            textbutton "Using birth control: ON" action [SetVariable("persistent.gal_bree.birth_control", False)]
        else:
            textbutton "Using birth control: OFF" action [SetVariable("persistent.gal_bree.birth_control", True)]

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_bree.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_bree.collared", False), SetVariable("bree.sub.max", 0), SetVariable("bree.sub.val", 0), SetVariable("bree.collared", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_bree.collared", True), SetVariable("bree.sub.max", 999), SetVariable("bree.sub.val", 999), SetVariable("bree.collared", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_bree.pregnant", False), Function(bree.unpreg), Function(renpy.show, "bree naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_bree.pregnant", True), Function(bree.set_counter, "pregnant", 9), SetVariable("bree.pregnant", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_bree.pubes", False), Function(bree.set_flag, "pubes", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_bree.pubes", True), Function(bree.set_flag, "pubes", True), Function(renpy.show, "bree naked")]

        null height 30

        if persistent.gal_bree.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_bree.piercing_clit", False), SetVariable("bree.piercings.clit.pierced", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_bree.piercing_clit", True), SetVariable("bree.piercings.clit.pierced", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.piercing_ears:
            textbutton "Piercing - Ears: ON" action [SetVariable("persistent.gal_bree.piercing_ears", False), SetVariable("bree.piercings.ears.pierced", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Piercing - Ears: OFF" action [SetVariable("persistent.gal_bree.piercing_ears", True), SetVariable("bree.piercings.ears.pierced", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.piercing_lips:
            textbutton "Piercing - Lips: ON" action [SetVariable("persistent.gal_bree.piercing_lips", False), SetVariable("bree.piercings.lips.pierced", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Piercing - Lips: OFF" action [SetVariable("persistent.gal_bree.piercing_lips", True), SetVariable("bree.piercings.lips.pierced", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_bree.piercing_navel", False), SetVariable("bree.piercings.navel.pierced", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_bree.piercing_navel", True), SetVariable("bree.piercings.navel.pierced", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_bree.piercing_nipples", False), SetVariable("bree.piercings.nipples.pierced", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_bree.piercing_nipples", True), SetVariable("bree.piercings.nipples.pierced", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_bree.piercing_nose", False), SetVariable("bree.piercings.nose.pierced", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_bree.piercing_nose", True), SetVariable("bree.piercings.nose.pierced", True), Function(renpy.show, "bree naked")]

        if persistent.gal_bree.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_bree.piercing_tongue", False), SetVariable("bree.piercings.tongue.pierced", False), Function(renpy.show, "bree naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_bree.piercing_tongue", True), SetVariable("bree.piercings.tongue.pierced", True), Function(renpy.show, "bree naked")]

label gal_cassidy_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_cassidy
    show cassidy naked
    call screen setup_cassidy
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_cassidy:
    python:
        if persistent.gal_cassidy.collared:
            cassidy.sub.max = 999
            cassidy.sub.val = 999
            cassidy.collared = True
        if persistent.gal_cassidy.pregnant:
            cassidy.set_counter("pregnant", 9)
            cassidy.pregnant = True
        if persistent.gal_cassidy.pubes:
            cassidy.set_flag("pubes", True)

        if persistent.gal_cassidy.piercing_clit:
            cassidy.piercings.clit.pierced = True
        if persistent.gal_cassidy.piercing_ears:
            cassidy.piercings.ears.pierced = True
        if persistent.gal_cassidy.piercing_eyebrow:
            cassidy.piercings.eyebrow.pierced = True
        if persistent.gal_cassidy.piercing_lips:
            cassidy.piercings.lips.pierced = True
        if persistent.gal_cassidy.piercing_navel:
            cassidy.piercings.navel.pierced = True
        if persistent.gal_cassidy.piercing_nipples:
            cassidy.piercings.nipples.pierced = True
        if persistent.gal_cassidy.piercing_nose:
            cassidy.piercings.nose.pierced = True
        if persistent.gal_cassidy.piercing_tongue:
            cassidy.piercings.tongue.pierced = True

        if persistent.gal_cassidy.had_sex:
            cassidy.set_flag("sex", 999, "permanent", "+")
        if persistent.gal_cassidy.likes_cum:
            cassidy.love.max = 999
            cassidy.love.val = 999
        if persistent.gal_cassidy.birth_control:
            cassidy.set_flag("pill", True)
    return

screen setup_cassidy():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_cassidy.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_cassidy.collared", False), SetVariable("cassidy.sub.max", 0), SetVariable("cassidy.sub.val", 0), SetVariable("cassidy.collared", False), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_cassidy.collared", True), SetVariable("cassidy.sub.max", 999), SetVariable("cassidy.sub.val", 999), SetVariable("cassidy.collared", True), Function(renpy.show, "cassidy naked")]

        if persistent.gal_cassidy.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_cassidy.pregnant", False), Function(cassidy.unpreg), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_cassidy.pregnant", True), Function(cassidy.set_counter, "pregnant", 9), SetVariable("cassidy.pregnant", True), Function(renpy.show, "cassidy naked")]

        null height 30

        if persistent.gal_cassidy.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_cassidy.piercing_clit", False), SetVariable("cassidy.piercings.clit.pierced", False), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_cassidy.piercing_clit", True), SetVariable("cassidy.piercings.clit.pierced", True), Function(renpy.show, "cassidy naked")]

        if persistent.gal_cassidy.piercing_eyebrow:
            textbutton "Piercing - Eyebrow: ON" action [SetVariable("persistent.gal_cassidy.piercing_eyebrow", False), SetVariable("cassidy.piercings.eyebrow.pierced", False), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Piercing - Eyebrow: OFF" action [SetVariable("persistent.gal_cassidy.piercing_eyebrow", True), SetVariable("cassidy.piercings.eyebrow.pierced", True), Function(renpy.show, "cassidy naked")]

        if persistent.gal_cassidy.piercing_lips:
            textbutton "Piercing - Lips: ON" action [SetVariable("persistent.gal_cassidy.piercing_lips", False), SetVariable("cassidy.piercings.lips.pierced", False), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Piercing - Lips: OFF" action [SetVariable("persistent.gal_cassidy.piercing_lips", True), SetVariable("cassidy.piercings.lips.pierced", True), Function(renpy.show, "cassidy naked")]

        if persistent.gal_cassidy.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_cassidy.piercing_navel", False), SetVariable("cassidy.piercings.navel.pierced", False), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_cassidy.piercing_navel", True), SetVariable("cassidy.piercings.navel.pierced", True), Function(renpy.show, "cassidy naked")]

        if persistent.gal_cassidy.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_cassidy.piercing_nipples", False), SetVariable("cassidy.piercings.nipples.pierced", False), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_cassidy.piercing_nipples", True), SetVariable("cassidy.piercings.nipples.pierced", True), Function(renpy.show, "cassidy naked")]

        if persistent.gal_cassidy.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_cassidy.piercing_nose", False), SetVariable("cassidy.piercings.nose.pierced", False), Function(renpy.show, "cassidy naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_cassidy.piercing_nose", True), SetVariable("cassidy.piercings.nose.pierced", True), Function(renpy.show, "cassidy naked")]

        null height 30

        if persistent.gal_cassidy.had_sex:
            textbutton "Had sex: ON" action [SetVariable("persistent.gal_cassidy.had_sex", False)]
        else:
            textbutton "Had sex: OFF" action [SetVariable("persistent.gal_cassidy.had_sex", True)]

        if persistent.gal_cassidy.likes_cum:
            textbutton "Likes cum inside: ON" action [SetVariable("persistent.gal_cassidy.likes_cum", False)]
        else:
            textbutton "Likes cum inside: OFF" action [SetVariable("persistent.gal_cassidy.likes_cum", True)]

        if persistent.gal_cassidy.birth_control:
            textbutton "Using birth control: ON" action [SetVariable("persistent.gal_cassidy.birth_control", False)]
        else:
            textbutton "Using birth control: OFF" action [SetVariable("persistent.gal_cassidy.birth_control", True)]

label gal_hanna_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_hanna
    show hanna naked
    call screen setup_hanna
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_hanna:
    python:
        if persistent.gal_hanna.collared:
            hanna.sub.max = 999
            hanna.sub.val = 999
            hanna.collared = True
        if persistent.gal_hanna.pregnant:
            hanna.set_counter("pregnant", 9)
            hanna.pregnant = True
        if persistent.gal_hanna.pubes:
            hanna.set_flag("pubes", True)

        if persistent.gal_hanna.piercing_clit:
            hanna.piercings.clit.pierced = True
        if persistent.gal_hanna.piercing_ears:
            hanna.piercings.ears.pierced = True
        if persistent.gal_hanna.piercing_eyebrow:
            hanna.piercings.eyebrow.pierced = True
        if persistent.gal_hanna.piercing_lips:
            hanna.piercings.lips.pierced = True
        if persistent.gal_hanna.piercing_navel:
            hanna.piercings.navel.pierced = True
        if persistent.gal_hanna.piercing_nipples:
            hanna.piercings.nipples.pierced = True
        if persistent.gal_hanna.piercing_nose:
            hanna.piercings.nose.pierced = True
        if persistent.gal_hanna.piercing_tongue:
            hanna.piercings.tongue.pierced = True

        if persistent.gal_hanna.had_sex:
            hanna.set_flag("sex", 999, "permanent", "+")
        if persistent.gal_hanna.likes_cum:
            hanna.love.max = 999
            hanna.love.val = 999
        if persistent.gal_hanna.birth_control:
            hanna.set_flag("pill", True)
    return

screen setup_hanna():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_hanna.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_hanna.collared", False), SetVariable("hanna.sub.max", 0), SetVariable("hanna.sub.val", 0), SetVariable("hanna.collared", False), Function(renpy.show, "hanna naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_hanna.collared", True), SetVariable("hanna.sub.max", 999), SetVariable("hanna.sub.val", 999), SetVariable("hanna.collared", True), Function(renpy.show, "hanna naked")]

        if persistent.gal_hanna.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_hanna.pregnant", False), Function(hanna.unpreg), Function(renpy.show, "hanna naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_hanna.pregnant", True), Function(hanna.set_counter, "pregnant", 9), SetVariable("hanna.pregnant", True), Function(renpy.show, "hanna naked")]

        null height 30

        if persistent.gal_hanna.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_hanna.piercing_clit", False), SetVariable("hanna.piercings.clit.pierced", False), Function(renpy.show, "hanna naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_hanna.piercing_clit", True), SetVariable("hanna.piercings.clit.pierced", True), Function(renpy.show, "hanna naked")]

        if persistent.gal_hanna.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_hanna.piercing_navel", False), SetVariable("hanna.piercings.navel.pierced", False), Function(renpy.show, "hanna naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_hanna.piercing_navel", True), SetVariable("hanna.piercings.navel.pierced", True), Function(renpy.show, "hanna naked")]

        if persistent.gal_hanna.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_hanna.piercing_nipples", False), SetVariable("hanna.piercings.nipples.pierced", False), Function(renpy.show, "hanna naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_hanna.piercing_nipples", True), SetVariable("hanna.piercings.nipples.pierced", True), Function(renpy.show, "hanna naked")]

        if persistent.gal_hanna.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_hanna.piercing_nose", False), SetVariable("hanna.piercings.nose.pierced", False), Function(renpy.show, "hanna naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_hanna.piercing_nose", True), SetVariable("hanna.piercings.nose.pierced", True), Function(renpy.show, "hanna naked")]

        if persistent.gal_hanna.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_hanna.piercing_tongue", False), SetVariable("hanna.piercings.tongue.pierced", False), Function(renpy.show, "hanna naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_hanna.piercing_tongue", True), SetVariable("hanna.piercings.tongue.pierced", True), Function(renpy.show, "hanna naked")]

        null height 30

        if persistent.gal_hanna.had_sex:
            textbutton "Had sex: ON" action [SetVariable("persistent.gal_hanna.had_sex", False)]
        else:
            textbutton "Had sex: OFF" action [SetVariable("persistent.gal_hanna.had_sex", True)]

        if persistent.gal_hanna.likes_cum:
            textbutton "Likes cum inside: ON" action [SetVariable("persistent.gal_hanna.likes_cum", False)]
        else:
            textbutton "Likes cum inside: OFF" action [SetVariable("persistent.gal_hanna.likes_cum", True)]

        if persistent.gal_hanna.birth_control:
            textbutton "Using birth control: ON" action [SetVariable("persistent.gal_hanna.birth_control", False)]
        else:
            textbutton "Using birth control: OFF" action [SetVariable("persistent.gal_hanna.birth_control", True)]

label gal_sasha_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_sasha
    show sasha naked
    call screen setup_sasha
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_sasha:
    python:
        if persistent.gal_sasha.collared:
            sasha.sub.max = 999
            sasha.sub.val = 999
            sasha.collared = True
        if persistent.gal_sasha.pregnant:
            sasha.set_counter("pregnant", 9)
            sasha.pregnant = True
        if persistent.gal_sasha.pubes:
            sasha.set_flag("pubes", True)

        if persistent.gal_sasha.piercing_clit:
            sasha.piercings.clit.pierced = True
        if persistent.gal_sasha.piercing_ears:
            sasha.piercings.ears.pierced = True
        if persistent.gal_sasha.piercing_eyebrow:
            sasha.piercings.eyebrow.pierced = True
        if persistent.gal_sasha.piercing_lips:
            sasha.piercings.lips.pierced = True
        if persistent.gal_sasha.piercing_navel:
            sasha.piercings.navel.pierced = True
        if persistent.gal_sasha.piercing_nipples:
            sasha.piercings.nipples.pierced = True
        if persistent.gal_sasha.piercing_nose:
            sasha.piercings.nose.pierced = True
        if persistent.gal_sasha.piercing_tongue:
            sasha.piercings.tongue.pierced = True
    return

screen setup_sasha():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_sasha.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_sasha.collared", False), SetVariable("sasha.sub.max", 0), SetVariable("sasha.sub.val", 0), SetVariable("sasha.collared", False), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_sasha.collared", True), SetVariable("sasha.sub.max", 999), SetVariable("sasha.sub.val", 999), SetVariable("sasha.collared", True), Function(renpy.show, "sasha naked")]

        if persistent.gal_sasha.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_sasha.pregnant", False), Function(sasha.unpreg), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_sasha.pregnant", True), Function(sasha.set_counter, "pregnant", 9), SetVariable("sasha.pregnant", True), Function(renpy.show, "sasha naked")]

        if persistent.gal_sasha.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_sasha.pubes", False), Function(sasha.set_flag, "pubes", False), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_sasha.pubes", True), Function(sasha.set_flag, "pubes", True), Function(renpy.show, "sasha naked")]

        null height 30

        if persistent.gal_sasha.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_sasha.piercing_clit", False), SetVariable("sasha.piercings.clit.pierced", False), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_sasha.piercing_clit", True), SetVariable("sasha.piercings.clit.pierced", True), Function(renpy.show, "sasha naked")]

        if persistent.gal_sasha.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_sasha.piercing_navel", False), SetVariable("sasha.piercings.navel.pierced", False), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_sasha.piercing_navel", True), SetVariable("sasha.piercings.navel.pierced", True), Function(renpy.show, "sasha naked")]

        if persistent.gal_sasha.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_sasha.piercing_nipples", False), SetVariable("sasha.piercings.nipples.pierced", False), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_sasha.piercing_nipples", True), SetVariable("sasha.piercings.nipples.pierced", True), Function(renpy.show, "sasha naked")]

        if persistent.gal_sasha.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_sasha.piercing_nose", False), SetVariable("sasha.piercings.nose.pierced", False), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_sasha.piercing_nose", True), SetVariable("sasha.piercings.nose.pierced", True), Function(renpy.show, "sasha naked")]

        if persistent.gal_sasha.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_sasha.piercing_tongue", False), SetVariable("sasha.piercings.tongue.pierced", False), Function(renpy.show, "sasha naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_sasha.piercing_tongue", True), SetVariable("sasha.piercings.tongue.pierced", True), Function(renpy.show, "sasha naked")]

label gal_amy_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_amy
    show amy naked
    call screen setup_amy
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_amy:
    python:
        if persistent.gal_amy.collared:
            amy.sub.max = 999
            amy.sub.val = 999
            amy.collared = True
        if persistent.gal_amy.pregnant:
            amy.set_counter("pregnant", 9)
            amy.pregnant = True
        if persistent.gal_amy.pubes:
            amy.set_flag("pubes", True)

        if persistent.gal_amy.piercing_clit:
            amy.piercings.clit.pierced = True
        if persistent.gal_amy.piercing_ears:
            amy.piercings.ears.pierced = True
        if persistent.gal_amy.piercing_eyebrow:
            amy.piercings.eyebrow.pierced = True
        if persistent.gal_amy.piercing_lips:
            amy.piercings.lips.pierced = True
        if persistent.gal_amy.piercing_navel:
            amy.piercings.navel.pierced = True
        if persistent.gal_amy.piercing_nipples:
            amy.piercings.nipples.pierced = True
        if persistent.gal_amy.piercing_nose:
            amy.piercings.nose.pierced = True
        if persistent.gal_amy.piercing_tongue:
            amy.piercings.tongue.pierced = True
    return

screen setup_amy():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_amy.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_amy.collared", False), SetVariable("amy.sub.max", 0), SetVariable("amy.sub.val", 0), SetVariable("amy.collared", False), Function(renpy.show, "amy naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_amy.collared", True), SetVariable("amy.sub.max", 999), SetVariable("amy.sub.val", 999), SetVariable("amy.collared", True), Function(renpy.show, "amy naked")]

        if persistent.gal_amy.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_amy.pregnant", False), Function(amy.unpreg), Function(renpy.show, "amy naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_amy.pregnant", True), Function(amy.set_counter, "pregnant", 9), SetVariable("amy.pregnant", True), Function(renpy.show, "amy naked")]

        if persistent.gal_amy.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_amy.pubes", False), Function(amy.set_flag, "pubes", False), Function(renpy.show, "amy naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_amy.pubes", True), Function(amy.set_flag, "pubes", True), Function(renpy.show, "amy naked")]

        null height 30

        if persistent.gal_amy.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_amy.piercing_clit", False), SetVariable("amy.piercings.clit.pierced", False), Function(renpy.show, "amy naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_amy.piercing_clit", True), SetVariable("amy.piercings.clit.pierced", True), Function(renpy.show, "amy naked")]

        if persistent.gal_amy.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_amy.piercing_navel", False), SetVariable("amy.piercings.navel.pierced", False), Function(renpy.show, "amy naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_amy.piercing_navel", True), SetVariable("amy.piercings.navel.pierced", True), Function(renpy.show, "amy naked")]

        if persistent.gal_amy.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_amy.piercing_nipples", False), SetVariable("amy.piercings.nipples.pierced", False), Function(renpy.show, "amy naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_amy.piercing_nipples", True), SetVariable("amy.piercings.nipples.pierced", True), Function(renpy.show, "amy naked")]

        if persistent.gal_amy.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_amy.piercing_nose", False), SetVariable("amy.piercings.nose.pierced", False), Function(renpy.show, "amy naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_amy.piercing_nose", True), SetVariable("amy.piercings.nose.pierced", True), Function(renpy.show, "amy naked")]

        if persistent.gal_amy.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_amy.piercing_tongue", False), SetVariable("amy.piercings.tongue.pierced", False), Function(renpy.show, "amy naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_amy.piercing_tongue", True), SetVariable("amy.piercings.tongue.pierced", True), Function(renpy.show, "amy naked")]

label gal_angela_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_angela
    show angela naked
    call screen setup_angela
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_angela:
    python:
        if persistent.gal_angela.collared:
            angela.sub.max = 999
            angela.sub.val = 999
            angela.collared = True
        if persistent.gal_angela.pregnant:
            angela.set_counter("pregnant", 9)
            angela.pregnant = True
        if persistent.gal_angela.pubes:
            angela.set_flag("pubes", True)

        if persistent.gal_angela.piercing_clit:
            angela.piercings.clit.pierced = True
        if persistent.gal_angela.piercing_ears:
            angela.piercings.ears.pierced = True
        if persistent.gal_angela.piercing_eyebrow:
            angela.piercings.eyebrow.pierced = True
        if persistent.gal_angela.piercing_lips:
            angela.piercings.lips.pierced = True
        if persistent.gal_angela.piercing_navel:
            angela.piercings.navel.pierced = True
        if persistent.gal_angela.piercing_nipples:
            angela.piercings.nipples.pierced = True
        if persistent.gal_angela.piercing_nose:
            angela.piercings.nose.pierced = True
        if persistent.gal_angela.piercing_tongue:
            angela.piercings.tongue.pierced = True
    return

screen setup_angela():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_angela.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_angela.collared", False), SetVariable("angela.sub.max", 0), SetVariable("angela.sub.val", 0), SetVariable("angela.collared", False), Function(renpy.show, "angela naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_angela.collared", True), SetVariable("angela.sub.max", 999), SetVariable("angela.sub.val", 999), SetVariable("angela.collared", True), Function(renpy.show, "angela naked")]

        if persistent.gal_angela.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_angela.pregnant", False), Function(angela.unpreg), Function(renpy.show, "angela naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_angela.pregnant", True), Function(angela.set_counter, "pregnant", 9), SetVariable("angela.pregnant", True), Function(renpy.show, "angela naked")]

        if persistent.gal_angela.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_angela.pubes", False), Function(angela.set_flag, "pubes", False), Function(renpy.show, "angela naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_angela.pubes", True), Function(angela.set_flag, "pubes", True), Function(renpy.show, "angela naked")]

        null height 30

        if persistent.gal_angela.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_angela.piercing_clit", False), SetVariable("angela.piercings.clit.pierced", False), Function(renpy.show, "angela naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_angela.piercing_clit", True), SetVariable("angela.piercings.clit.pierced", True), Function(renpy.show, "angela naked")]

        if persistent.gal_angela.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_angela.piercing_navel", False), SetVariable("angela.piercings.navel.pierced", False), Function(renpy.show, "angela naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_angela.piercing_navel", True), SetVariable("angela.piercings.navel.pierced", True), Function(renpy.show, "angela naked")]

        if persistent.gal_angela.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_angela.piercing_nipples", False), SetVariable("angela.piercings.nipples.pierced", False), Function(renpy.show, "angela naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_angela.piercing_nipples", True), SetVariable("angela.piercings.nipples.pierced", True), Function(renpy.show, "angela naked")]

        if persistent.gal_angela.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_angela.piercing_nose", False), SetVariable("angela.piercings.nose.pierced", False), Function(renpy.show, "angela naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_angela.piercing_nose", True), SetVariable("angela.piercings.nose.pierced", True), Function(renpy.show, "angela naked")]

        if persistent.gal_angela.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_angela.piercing_tongue", False), SetVariable("angela.piercings.tongue.pierced", False), Function(renpy.show, "angela naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_angela.piercing_tongue", True), SetVariable("angela.piercings.tongue.pierced", True), Function(renpy.show, "angela naked")]

label gal_ayesha_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_ayesha
    show ayesha naked
    call screen setup_ayesha
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_ayesha:
    python:
        if persistent.gal_ayesha.collared:
            ayesha.sub.max = 999
            ayesha.sub.val = 999
            ayesha.collared = True
        if persistent.gal_ayesha.pregnant:
            ayesha.set_counter("pregnant", 9)
            ayesha.pregnant = True
        if persistent.gal_ayesha.pubes:
            ayesha.set_flag("pubes", True)

        if persistent.gal_ayesha.piercing_clit:
            ayesha.piercings.clit.pierced = True
        if persistent.gal_ayesha.piercing_ears:
            ayesha.piercings.ears.pierced = True
        if persistent.gal_ayesha.piercing_eyebrow:
            ayesha.piercings.eyebrow.pierced = True
        if persistent.gal_ayesha.piercing_lips:
            ayesha.piercings.lips.pierced = True
        if persistent.gal_ayesha.piercing_navel:
            ayesha.piercings.navel.pierced = True
        if persistent.gal_ayesha.piercing_nipples:
            ayesha.piercings.nipples.pierced = True
        if persistent.gal_ayesha.piercing_nose:
            ayesha.piercings.nose.pierced = True
        if persistent.gal_ayesha.piercing_tongue:
            ayesha.piercings.tongue.pierced = True
    return

screen setup_ayesha():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_ayesha.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_ayesha.collared", False), SetVariable("ayesha.sub.max", 0), SetVariable("ayesha.sub.val", 0), SetVariable("ayesha.collared", False), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_ayesha.collared", True), SetVariable("ayesha.sub.max", 999), SetVariable("ayesha.sub.val", 999), SetVariable("ayesha.collared", True), Function(renpy.show, "ayesha naked")]

        if persistent.gal_ayesha.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_ayesha.pregnant", False), Function(ayesha.unpreg), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_ayesha.pregnant", True), Function(ayesha.set_counter, "pregnant", 9), SetVariable("ayesha.pregnant", True), Function(renpy.show, "ayesha naked")]

        if persistent.gal_ayesha.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_ayesha.pubes", False), Function(ayesha.set_flag, "pubes", False), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_ayesha.pubes", True), Function(ayesha.set_flag, "pubes", True), Function(renpy.show, "ayesha naked")]

        null height 30

        if persistent.gal_ayesha.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_ayesha.piercing_clit", False), SetVariable("ayesha.piercings.clit.pierced", False), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_ayesha.piercing_clit", True), SetVariable("ayesha.piercings.clit.pierced", True), Function(renpy.show, "ayesha naked")]

        if persistent.gal_ayesha.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_ayesha.piercing_navel", False), SetVariable("ayesha.piercings.navel.pierced", False), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_ayesha.piercing_navel", True), SetVariable("ayesha.piercings.navel.pierced", True), Function(renpy.show, "ayesha naked")]

        if persistent.gal_ayesha.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_ayesha.piercing_nipples", False), SetVariable("ayesha.piercings.nipples.pierced", False), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_ayesha.piercing_nipples", True), SetVariable("ayesha.piercings.nipples.pierced", True), Function(renpy.show, "ayesha naked")]

        if persistent.gal_ayesha.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_ayesha.piercing_nose", False), SetVariable("ayesha.piercings.nose.pierced", False), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_ayesha.piercing_nose", True), SetVariable("ayesha.piercings.nose.pierced", True), Function(renpy.show, "ayesha naked")]

        if persistent.gal_ayesha.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_ayesha.piercing_tongue", False), SetVariable("ayesha.piercings.tongue.pierced", False), Function(renpy.show, "ayesha naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_ayesha.piercing_tongue", True), SetVariable("ayesha.piercings.tongue.pierced", True), Function(renpy.show, "ayesha naked")]

label gal_camila_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_camila
    show camila naked
    call screen setup_camila
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_camila:
    python:
        if persistent.gal_camila.collared:
            camila.sub.max = 999
            camila.sub.val = 999
            camila.collared = True
        if persistent.gal_camila.pregnant:
            camila.set_counter("pregnant", 9)
            camila.pregnant = True
        if persistent.gal_camila.pubes:
            camila.set_flag("pubes", True)

        if persistent.gal_camila.piercing_clit:
            camila.piercings.clit.pierced = True
        if persistent.gal_camila.piercing_ears:
            camila.piercings.ears.pierced = True
        if persistent.gal_camila.piercing_eyebrow:
            camila.piercings.eyebrow.pierced = True
        if persistent.gal_camila.piercing_lips:
            camila.piercings.lips.pierced = True
        if persistent.gal_camila.piercing_navel:
            camila.piercings.navel.pierced = True
        if persistent.gal_camila.piercing_nipples:
            camila.piercings.nipples.pierced = True
        if persistent.gal_camila.piercing_nose:
            camila.piercings.nose.pierced = True
        if persistent.gal_camila.piercing_tongue:
            camila.piercings.tongue.pierced = True
    return

screen setup_camila():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_camila.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_camila.collared", False), SetVariable("camila.sub.max", 0), SetVariable("camila.sub.val", 0), SetVariable("camila.collared", False), Function(renpy.show, "camila naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_camila.collared", True), SetVariable("camila.sub.max", 999), SetVariable("camila.sub.val", 999), SetVariable("camila.collared", True), Function(renpy.show, "camila naked")]

        if persistent.gal_camila.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_camila.pregnant", False), Function(camila.unpreg), Function(renpy.show, "camila naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_camila.pregnant", True), Function(camila.set_counter, "pregnant", 9), SetVariable("camila.pregnant", True), Function(renpy.show, "camila naked")]

        if persistent.gal_camila.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_camila.pubes", False), Function(camila.set_flag, "pubes", False), Function(renpy.show, "camila naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_camila.pubes", True), Function(camila.set_flag, "pubes", True), Function(renpy.show, "camila naked")]

        null height 30

        if persistent.gal_camila.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_camila.piercing_clit", False), SetVariable("camila.piercings.clit.pierced", False), Function(renpy.show, "camila naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_camila.piercing_clit", True), SetVariable("camila.piercings.clit.pierced", True), Function(renpy.show, "camila naked")]

        if persistent.gal_camila.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_camila.piercing_navel", False), SetVariable("camila.piercings.navel.pierced", False), Function(renpy.show, "camila naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_camila.piercing_navel", True), SetVariable("camila.piercings.navel.pierced", True), Function(renpy.show, "camila naked")]

        if persistent.gal_camila.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_camila.piercing_nipples", False), SetVariable("camila.piercings.nipples.pierced", False), Function(renpy.show, "camila naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_camila.piercing_nipples", True), SetVariable("camila.piercings.nipples.pierced", True), Function(renpy.show, "camila naked")]

        if persistent.gal_camila.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_camila.piercing_nose", False), SetVariable("camila.piercings.nose.pierced", False), Function(renpy.show, "camila naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_camila.piercing_nose", True), SetVariable("camila.piercings.nose.pierced", True), Function(renpy.show, "camila naked")]

        if persistent.gal_camila.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_camila.piercing_tongue", False), SetVariable("camila.piercings.tongue.pierced", False), Function(renpy.show, "camila naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_camila.piercing_tongue", True), SetVariable("camila.piercings.tongue.pierced", True), Function(renpy.show, "camila naked")]

label gal_cherie_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_cherie
    show cherie naked
    call screen setup_cherie
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_cherie:
    python:
        if persistent.gal_cherie.collared:
            cherie.sub.max = 999
            cherie.sub.val = 999
            cherie.collared = True
        if persistent.gal_cherie.pregnant:
            cherie.set_counter("pregnant", 9)
            cherie.pregnant = True
        if persistent.gal_cherie.pubes:
            cherie.set_flag("pubes", True)

        if persistent.gal_cherie.piercing_clit:
            cherie.piercings.clit.pierced = True
        if persistent.gal_cherie.piercing_ears:
            cherie.piercings.ears.pierced = True
        if persistent.gal_cherie.piercing_eyebrow:
            cherie.piercings.eyebrow.pierced = True
        if persistent.gal_cherie.piercing_lips:
            cherie.piercings.lips.pierced = True
        if persistent.gal_cherie.piercing_navel:
            cherie.piercings.navel.pierced = True
        if persistent.gal_cherie.piercing_nipples:
            cherie.piercings.nipples.pierced = True
        if persistent.gal_cherie.piercing_nose:
            cherie.piercings.nose.pierced = True
        if persistent.gal_cherie.piercing_tongue:
            cherie.piercings.tongue.pierced = True
    return

screen setup_cherie():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_cherie.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_cherie.collared", False), SetVariable("cherie.sub.max", 0), SetVariable("cherie.sub.val", 0), SetVariable("cherie.collared", False), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_cherie.collared", True), SetVariable("cherie.sub.max", 999), SetVariable("cherie.sub.val", 999), SetVariable("cherie.collared", True), Function(renpy.show, "cherie naked")]

        if persistent.gal_cherie.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_cherie.pregnant", False), Function(cherie.unpreg), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_cherie.pregnant", True), Function(cherie.set_counter, "pregnant", 9), SetVariable("cherie.pregnant", True), Function(renpy.show, "cherie naked")]

        if persistent.gal_cherie.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_cherie.pubes", False), Function(cherie.set_flag, "pubes", False), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_cherie.pubes", True), Function(cherie.set_flag, "pubes", True), Function(renpy.show, "cherie naked")]

        null height 30

        if persistent.gal_cherie.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_cherie.piercing_clit", False), SetVariable("cherie.piercings.clit.pierced", False), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_cherie.piercing_clit", True), SetVariable("cherie.piercings.clit.pierced", True), Function(renpy.show, "cherie naked")]

        if persistent.gal_cherie.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_cherie.piercing_navel", False), SetVariable("cherie.piercings.navel.pierced", False), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_cherie.piercing_navel", True), SetVariable("cherie.piercings.navel.pierced", True), Function(renpy.show, "cherie naked")]

        if persistent.gal_cherie.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_cherie.piercing_nipples", False), SetVariable("cherie.piercings.nipples.pierced", False), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_cherie.piercing_nipples", True), SetVariable("cherie.piercings.nipples.pierced", True), Function(renpy.show, "cherie naked")]

        if persistent.gal_cherie.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_cherie.piercing_nose", False), SetVariable("cherie.piercings.nose.pierced", False), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_cherie.piercing_nose", True), SetVariable("cherie.piercings.nose.pierced", True), Function(renpy.show, "cherie naked")]

        if persistent.gal_cherie.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_cherie.piercing_tongue", False), SetVariable("cherie.piercings.tongue.pierced", False), Function(renpy.show, "cherie naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_cherie.piercing_tongue", True), SetVariable("cherie.piercings.tongue.pierced", True), Function(renpy.show, "cherie naked")]

label gal_emma_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_emma
    show emma naked
    call screen setup_emma
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_emma:
    python:
        if persistent.gal_emma.collared:
            emma.sub.max = 999
            emma.sub.val = 999
            emma.collared = True
        if persistent.gal_emma.pregnant:
            emma.set_counter("pregnant", 9)
            emma.pregnant = True
        if persistent.gal_emma.pubes:
            emma.set_flag("pubes", True)

        if persistent.gal_emma.piercing_clit:
            emma.piercings.clit.pierced = True
        if persistent.gal_emma.piercing_ears:
            emma.piercings.ears.pierced = True
        if persistent.gal_emma.piercing_eyebrow:
            emma.piercings.eyebrow.pierced = True
        if persistent.gal_emma.piercing_lips:
            emma.piercings.lips.pierced = True
        if persistent.gal_emma.piercing_navel:
            emma.piercings.navel.pierced = True
        if persistent.gal_emma.piercing_nipples:
            emma.piercings.nipples.pierced = True
        if persistent.gal_emma.piercing_nose:
            emma.piercings.nose.pierced = True
        if persistent.gal_emma.piercing_tongue:
            emma.piercings.tongue.pierced = True
    return

screen setup_emma():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_emma.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_emma.collared", False), SetVariable("emma.sub.max", 0), SetVariable("emma.sub.val", 0), SetVariable("emma.collared", False), Function(renpy.show, "emma naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_emma.collared", True), SetVariable("emma.sub.max", 999), SetVariable("emma.sub.val", 999), SetVariable("emma.collared", True), Function(renpy.show, "emma naked")]

        if persistent.gal_emma.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_emma.pregnant", False), Function(emma.unpreg), Function(renpy.show, "emma naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_emma.pregnant", True), Function(emma.set_counter, "pregnant", 9), SetVariable("emma.pregnant", True), Function(renpy.show, "emma naked")]

        if persistent.gal_emma.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_emma.pubes", False), Function(emma.set_flag, "pubes", False), Function(renpy.show, "emma naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_emma.pubes", True), Function(emma.set_flag, "pubes", True), Function(renpy.show, "emma naked")]

        null height 30

        if persistent.gal_emma.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_emma.piercing_clit", False), SetVariable("emma.piercings.clit.pierced", False), Function(renpy.show, "emma naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_emma.piercing_clit", True), SetVariable("emma.piercings.clit.pierced", True), Function(renpy.show, "emma naked")]

        if persistent.gal_emma.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_emma.piercing_navel", False), SetVariable("emma.piercings.navel.pierced", False), Function(renpy.show, "emma naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_emma.piercing_navel", True), SetVariable("emma.piercings.navel.pierced", True), Function(renpy.show, "emma naked")]

        if persistent.gal_emma.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_emma.piercing_nipples", False), SetVariable("emma.piercings.nipples.pierced", False), Function(renpy.show, "emma naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_emma.piercing_nipples", True), SetVariable("emma.piercings.nipples.pierced", True), Function(renpy.show, "emma naked")]

        if persistent.gal_emma.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_emma.piercing_nose", False), SetVariable("emma.piercings.nose.pierced", False), Function(renpy.show, "emma naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_emma.piercing_nose", True), SetVariable("emma.piercings.nose.pierced", True), Function(renpy.show, "emma naked")]

        if persistent.gal_emma.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_emma.piercing_tongue", False), SetVariable("emma.piercings.tongue.pierced", False), Function(renpy.show, "emma naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_emma.piercing_tongue", True), SetVariable("emma.piercings.tongue.pierced", True), Function(renpy.show, "emma naked")]

label gal_harmony_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_harmony
    show harmony naked
    call screen setup_harmony
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_harmony:
    python:
        if persistent.gal_harmony.collared:
            harmony.sub.max = 999
            harmony.sub.val = 999
            harmony.collared = True
        if persistent.gal_harmony.pregnant:
            harmony.set_counter("pregnant", 9)
            harmony.pregnant = True
        if persistent.gal_harmony.pubes:
            harmony.set_flag("pubes", True)

        if persistent.gal_harmony.piercing_clit:
            harmony.piercings.clit.pierced = True
        if persistent.gal_harmony.piercing_ears:
            harmony.piercings.ears.pierced = True
        if persistent.gal_harmony.piercing_eyebrow:
            harmony.piercings.eyebrow.pierced = True
        if persistent.gal_harmony.piercing_lips:
            harmony.piercings.lips.pierced = True
        if persistent.gal_harmony.piercing_navel:
            harmony.piercings.navel.pierced = True
        if persistent.gal_harmony.piercing_nipples:
            harmony.piercings.nipples.pierced = True
        if persistent.gal_harmony.piercing_nose:
            harmony.piercings.nose.pierced = True
        if persistent.gal_harmony.piercing_tongue:
            harmony.piercings.tongue.pierced = True
    return

screen setup_harmony():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_harmony.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_harmony.collared", False), SetVariable("harmony.sub.max", 0), SetVariable("harmony.sub.val", 0), SetVariable("harmony.collared", False), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_harmony.collared", True), SetVariable("harmony.sub.max", 999), SetVariable("harmony.sub.val", 999), SetVariable("harmony.collared", True), Function(renpy.show, "harmony naked")]

        if persistent.gal_harmony.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_harmony.pregnant", False), Function(harmony.unpreg), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_harmony.pregnant", True), Function(harmony.set_counter, "pregnant", 9), SetVariable("harmony.pregnant", True), Function(renpy.show, "harmony naked")]

        if persistent.gal_harmony.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_harmony.pubes", False), Function(harmony.set_flag, "pubes", False), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_harmony.pubes", True), Function(harmony.set_flag, "pubes", True), Function(renpy.show, "harmony naked")]

        null height 30

        if persistent.gal_harmony.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_harmony.piercing_clit", False), SetVariable("harmony.piercings.clit.pierced", False), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_harmony.piercing_clit", True), SetVariable("harmony.piercings.clit.pierced", True), Function(renpy.show, "harmony naked")]

        if persistent.gal_harmony.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_harmony.piercing_navel", False), SetVariable("harmony.piercings.navel.pierced", False), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_harmony.piercing_navel", True), SetVariable("harmony.piercings.navel.pierced", True), Function(renpy.show, "harmony naked")]

        if persistent.gal_harmony.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_harmony.piercing_nipples", False), SetVariable("harmony.piercings.nipples.pierced", False), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_harmony.piercing_nipples", True), SetVariable("harmony.piercings.nipples.pierced", True), Function(renpy.show, "harmony naked")]

        if persistent.gal_harmony.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_harmony.piercing_nose", False), SetVariable("harmony.piercings.nose.pierced", False), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_harmony.piercing_nose", True), SetVariable("harmony.piercings.nose.pierced", True), Function(renpy.show, "harmony naked")]

        if persistent.gal_harmony.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_harmony.piercing_tongue", False), SetVariable("harmony.piercings.tongue.pierced", False), Function(renpy.show, "harmony naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_harmony.piercing_tongue", True), SetVariable("harmony.piercings.tongue.pierced", True), Function(renpy.show, "harmony naked")]

label gal_kat_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_kat
    show kat naked
    call screen setup_kat
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_kat:
    python:
        if persistent.gal_kat.collared:
            kat.sub.max = 999
            kat.sub.val = 999
            kat.collared = True
        if persistent.gal_kat.pregnant:
            kat.set_counter("pregnant", 9)
            kat.pregnant = True
        if persistent.gal_kat.pubes:
            kat.set_flag("pubes", True)

        if persistent.gal_kat.piercing_clit:
            kat.piercings.clit.pierced = True
        if persistent.gal_kat.piercing_ears:
            kat.piercings.ears.pierced = True
        if persistent.gal_kat.piercing_eyebrow:
            kat.piercings.eyebrow.pierced = True
        if persistent.gal_kat.piercing_lips:
            kat.piercings.lips.pierced = True
        if persistent.gal_kat.piercing_navel:
            kat.piercings.navel.pierced = True
        if persistent.gal_kat.piercing_nipples:
            kat.piercings.nipples.pierced = True
        if persistent.gal_kat.piercing_nose:
            kat.piercings.nose.pierced = True
        if persistent.gal_kat.piercing_tongue:
            kat.piercings.tongue.pierced = True
    return

screen setup_kat():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_kat.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_kat.collared", False), SetVariable("kat.sub.max", 0), SetVariable("kat.sub.val", 0), SetVariable("kat.collared", False), Function(renpy.show, "kat naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_kat.collared", True), SetVariable("kat.sub.max", 999), SetVariable("kat.sub.val", 999), SetVariable("kat.collared", True), Function(renpy.show, "kat naked")]

        if persistent.gal_kat.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_kat.pregnant", False), Function(kat.unpreg), Function(renpy.show, "kat naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_kat.pregnant", True), Function(kat.set_counter, "pregnant", 9), SetVariable("kat.pregnant", True), Function(renpy.show, "kat naked")]

        if persistent.gal_kat.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_kat.pubes", False), Function(kat.set_flag, "pubes", False), Function(renpy.show, "kat naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_kat.pubes", True), Function(kat.set_flag, "pubes", True), Function(renpy.show, "kat naked")]

        null height 30

        if persistent.gal_kat.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_kat.piercing_clit", False), SetVariable("kat.piercings.clit.pierced", False), Function(renpy.show, "kat naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_kat.piercing_clit", True), SetVariable("kat.piercings.clit.pierced", True), Function(renpy.show, "kat naked")]

        if persistent.gal_kat.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_kat.piercing_navel", False), SetVariable("kat.piercings.navel.pierced", False), Function(renpy.show, "kat naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_kat.piercing_navel", True), SetVariable("kat.piercings.navel.pierced", True), Function(renpy.show, "kat naked")]

        if persistent.gal_kat.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_kat.piercing_nipples", False), SetVariable("kat.piercings.nipples.pierced", False), Function(renpy.show, "kat naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_kat.piercing_nipples", True), SetVariable("kat.piercings.nipples.pierced", True), Function(renpy.show, "kat naked")]

        if persistent.gal_kat.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_kat.piercing_nose", False), SetVariable("kat.piercings.nose.pierced", False), Function(renpy.show, "kat naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_kat.piercing_nose", True), SetVariable("kat.piercings.nose.pierced", True), Function(renpy.show, "kat naked")]

        if persistent.gal_kat.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_kat.piercing_tongue", False), SetVariable("kat.piercings.tongue.pierced", False), Function(renpy.show, "kat naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_kat.piercing_tongue", True), SetVariable("kat.piercings.tongue.pierced", True), Function(renpy.show, "kat naked")]

label gal_kleio_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_kleio
    show kleio naked
    call screen setup_kleio
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_kleio:
    python:
        if persistent.gal_kleio.collared:
            kleio.sub.max = 999
            kleio.sub.val = 999
            kleio.collared = True
        if persistent.gal_kleio.pregnant:
            kleio.set_counter("pregnant", 9)
            kleio.pregnant = True
        if persistent.gal_kleio.pubes:
            kleio.set_flag("pubes", True)

        if persistent.gal_kleio.piercing_clit:
            kleio.piercings.clit.pierced = True
        if persistent.gal_kleio.piercing_ears:
            kleio.piercings.ears.pierced = True
        if persistent.gal_kleio.piercing_eyebrow:
            kleio.piercings.eyebrow.pierced = True
        if persistent.gal_kleio.piercing_lips:
            kleio.piercings.lips.pierced = True
        if persistent.gal_kleio.piercing_navel:
            kleio.piercings.navel.pierced = True
        if persistent.gal_kleio.piercing_nipples:
            kleio.piercings.nipples.pierced = True
        if persistent.gal_kleio.piercing_nose:
            kleio.piercings.nose.pierced = True
        if persistent.gal_kleio.piercing_tongue:
            kleio.piercings.tongue.pierced = True
    return

screen setup_kleio():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_kleio.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_kleio.collared", False), SetVariable("kleio.sub.max", 0), SetVariable("kleio.sub.val", 0), SetVariable("kleio.collared", False), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_kleio.collared", True), SetVariable("kleio.sub.max", 999), SetVariable("kleio.sub.val", 999), SetVariable("kleio.collared", True), Function(renpy.show, "kleio naked")]

        if persistent.gal_kleio.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_kleio.pregnant", False), Function(kleio.unpreg), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_kleio.pregnant", True), Function(kleio.set_counter, "pregnant", 9), SetVariable("kleio.pregnant", True), Function(renpy.show, "kleio naked")]

        if persistent.gal_kleio.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_kleio.pubes", False), Function(kleio.set_flag, "pubes", False), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_kleio.pubes", True), Function(kleio.set_flag, "pubes", True), Function(renpy.show, "kleio naked")]

        null height 30

        if persistent.gal_kleio.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_kleio.piercing_clit", False), SetVariable("kleio.piercings.clit.pierced", False), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_kleio.piercing_clit", True), SetVariable("kleio.piercings.clit.pierced", True), Function(renpy.show, "kleio naked")]

        if persistent.gal_kleio.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_kleio.piercing_navel", False), SetVariable("kleio.piercings.navel.pierced", False), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_kleio.piercing_navel", True), SetVariable("kleio.piercings.navel.pierced", True), Function(renpy.show, "kleio naked")]

        if persistent.gal_kleio.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_kleio.piercing_nipples", False), SetVariable("kleio.piercings.nipples.pierced", False), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_kleio.piercing_nipples", True), SetVariable("kleio.piercings.nipples.pierced", True), Function(renpy.show, "kleio naked")]

        if persistent.gal_kleio.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_kleio.piercing_nose", False), SetVariable("kleio.piercings.nose.pierced", False), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_kleio.piercing_nose", True), SetVariable("kleio.piercings.nose.pierced", True), Function(renpy.show, "kleio naked")]

        if persistent.gal_kleio.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_kleio.piercing_tongue", False), SetVariable("kleio.piercings.tongue.pierced", False), Function(renpy.show, "kleio naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_kleio.piercing_tongue", True), SetVariable("kleio.piercings.tongue.pierced", True), Function(renpy.show, "kleio naked")]

label gal_kylie_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_kylie
    show kylie naked
    call screen setup_kylie
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_kylie:
    python:
        if persistent.gal_kylie.collared:
            kylie.sub.max = 999
            kylie.sub.val = 999
            kylie.collared = True
        if persistent.gal_kylie.pregnant:
            kylie.set_counter("pregnant", 9)
            kylie.pregnant = True
        if persistent.gal_kylie.pubes:
            kylie.set_flag("pubes", True)

        if persistent.gal_kylie.piercing_clit:
            kylie.piercings.clit.pierced = True
        if persistent.gal_kylie.piercing_ears:
            kylie.piercings.ears.pierced = True
        if persistent.gal_kylie.piercing_eyebrow:
            kylie.piercings.eyebrow.pierced = True
        if persistent.gal_kylie.piercing_lips:
            kylie.piercings.lips.pierced = True
        if persistent.gal_kylie.piercing_navel:
            kylie.piercings.navel.pierced = True
        if persistent.gal_kylie.piercing_nipples:
            kylie.piercings.nipples.pierced = True
        if persistent.gal_kylie.piercing_nose:
            kylie.piercings.nose.pierced = True
        if persistent.gal_kylie.piercing_tongue:
            kylie.piercings.tongue.pierced = True
    return

screen setup_kylie():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_kylie.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_kylie.collared", False), SetVariable("kylie.sub.max", 0), SetVariable("kylie.sub.val", 0), SetVariable("kylie.collared", False), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_kylie.collared", True), SetVariable("kylie.sub.max", 999), SetVariable("kylie.sub.val", 999), SetVariable("kylie.collared", True), Function(renpy.show, "kylie naked")]

        if persistent.gal_kylie.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_kylie.pregnant", False), Function(kylie.unpreg), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_kylie.pregnant", True), Function(kylie.set_counter, "pregnant", 9), SetVariable("kylie.pregnant", True), Function(renpy.show, "kylie naked")]

        if persistent.gal_kylie.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_kylie.pubes", False), Function(kylie.set_flag, "pubes", False), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_kylie.pubes", True), Function(kylie.set_flag, "pubes", True), Function(renpy.show, "kylie naked")]

        null height 30

        if persistent.gal_kylie.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_kylie.piercing_clit", False), SetVariable("kylie.piercings.clit.pierced", False), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_kylie.piercing_clit", True), SetVariable("kylie.piercings.clit.pierced", True), Function(renpy.show, "kylie naked")]

        if persistent.gal_kylie.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_kylie.piercing_navel", False), SetVariable("kylie.piercings.navel.pierced", False), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_kylie.piercing_navel", True), SetVariable("kylie.piercings.navel.pierced", True), Function(renpy.show, "kylie naked")]

        if persistent.gal_kylie.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_kylie.piercing_nipples", False), SetVariable("kylie.piercings.nipples.pierced", False), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_kylie.piercing_nipples", True), SetVariable("kylie.piercings.nipples.pierced", True), Function(renpy.show, "kylie naked")]

        if persistent.gal_kylie.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_kylie.piercing_nose", False), SetVariable("kylie.piercings.nose.pierced", False), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_kylie.piercing_nose", True), SetVariable("kylie.piercings.nose.pierced", True), Function(renpy.show, "kylie naked")]

        if persistent.gal_kylie.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_kylie.piercing_tongue", False), SetVariable("kylie.piercings.tongue.pierced", False), Function(renpy.show, "kylie naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_kylie.piercing_tongue", True), SetVariable("kylie.piercings.tongue.pierced", True), Function(renpy.show, "kylie naked")]

label gal_lavish_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_lavish
    show lavish naked
    call screen setup_lavish
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_lavish:
    python:
        if persistent.gal_lavish.collared:
            lavish.sub.max = 999
            lavish.sub.val = 999
            lavish.collared = True
        if persistent.gal_lavish.pregnant:
            lavish.set_counter("pregnant", 9)
            lavish.pregnant = True
        if persistent.gal_lavish.pubes:
            lavish.set_flag("pubes", True)

        if persistent.gal_lavish.piercing_clit:
            lavish.piercings.clit.pierced = True
        if persistent.gal_lavish.piercing_ears:
            lavish.piercings.ears.pierced = True
        if persistent.gal_lavish.piercing_eyebrow:
            lavish.piercings.eyebrow.pierced = True
        if persistent.gal_lavish.piercing_lips:
            lavish.piercings.lips.pierced = True
        if persistent.gal_lavish.piercing_navel:
            lavish.piercings.navel.pierced = True
        if persistent.gal_lavish.piercing_nipples:
            lavish.piercings.nipples.pierced = True
        if persistent.gal_lavish.piercing_nose:
            lavish.piercings.nose.pierced = True
        if persistent.gal_lavish.piercing_tongue:
            lavish.piercings.tongue.pierced = True
    return

screen setup_lavish():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_lavish.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_lavish.collared", False), SetVariable("lavish.sub.max", 0), SetVariable("lavish.sub.val", 0), SetVariable("lavish.collared", False), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_lavish.collared", True), SetVariable("lavish.sub.max", 999), SetVariable("lavish.sub.val", 999), SetVariable("lavish.collared", True), Function(renpy.show, "lavish naked")]

        if persistent.gal_lavish.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_lavish.pregnant", False), Function(lavish.unpreg), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_lavish.pregnant", True), Function(lavish.set_counter, "pregnant", 9), SetVariable("lavish.pregnant", True), Function(renpy.show, "lavish naked")]

        if persistent.gal_lavish.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_lavish.pubes", False), Function(lavish.set_flag, "pubes", False), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_lavish.pubes", True), Function(lavish.set_flag, "pubes", True), Function(renpy.show, "lavish naked")]

        null height 30

        if persistent.gal_lavish.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_lavish.piercing_clit", False), SetVariable("lavish.piercings.clit.pierced", False), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_lavish.piercing_clit", True), SetVariable("lavish.piercings.clit.pierced", True), Function(renpy.show, "lavish naked")]

        if persistent.gal_lavish.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_lavish.piercing_navel", False), SetVariable("lavish.piercings.navel.pierced", False), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_lavish.piercing_navel", True), SetVariable("lavish.piercings.navel.pierced", True), Function(renpy.show, "lavish naked")]

        if persistent.gal_lavish.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_lavish.piercing_nipples", False), SetVariable("lavish.piercings.nipples.pierced", False), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_lavish.piercing_nipples", True), SetVariable("lavish.piercings.nipples.pierced", True), Function(renpy.show, "lavish naked")]

        if persistent.gal_lavish.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_lavish.piercing_nose", False), SetVariable("lavish.piercings.nose.pierced", False), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_lavish.piercing_nose", True), SetVariable("lavish.piercings.nose.pierced", True), Function(renpy.show, "lavish naked")]

        if persistent.gal_lavish.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_lavish.piercing_tongue", False), SetVariable("lavish.piercings.tongue.pierced", False), Function(renpy.show, "lavish naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_lavish.piercing_tongue", True), SetVariable("lavish.piercings.tongue.pierced", True), Function(renpy.show, "lavish naked")]

label gal_lexi_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_lexi
    show lexi naked
    call screen setup_lexi
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_lexi:
    python:
        if persistent.gal_lexi.collared:
            lexi.sub.max = 999
            lexi.sub.val = 999
            lexi.collared = True
        if persistent.gal_lexi.pregnant:
            lexi.set_counter("pregnant", 9)
            lexi.pregnant = True
        if persistent.gal_lexi.pubes:
            lexi.set_flag("pubes", True)

        if persistent.gal_lexi.piercing_clit:
            lexi.piercings.clit.pierced = True
        if persistent.gal_lexi.piercing_ears:
            lexi.piercings.ears.pierced = True
        if persistent.gal_lexi.piercing_eyebrow:
            lexi.piercings.eyebrow.pierced = True
        if persistent.gal_lexi.piercing_lips:
            lexi.piercings.lips.pierced = True
        if persistent.gal_lexi.piercing_navel:
            lexi.piercings.navel.pierced = True
        if persistent.gal_lexi.piercing_nipples:
            lexi.piercings.nipples.pierced = True
        if persistent.gal_lexi.piercing_nose:
            lexi.piercings.nose.pierced = True
        if persistent.gal_lexi.piercing_tongue:
            lexi.piercings.tongue.pierced = True
    return

screen setup_lexi():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_lexi.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_lexi.collared", False), SetVariable("lexi.sub.max", 0), SetVariable("lexi.sub.val", 0), SetVariable("lexi.collared", False), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_lexi.collared", True), SetVariable("lexi.sub.max", 999), SetVariable("lexi.sub.val", 999), SetVariable("lexi.collared", True), Function(renpy.show, "lexi naked")]

        if persistent.gal_lexi.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_lexi.pregnant", False), Function(lexi.unpreg), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_lexi.pregnant", True), Function(lexi.set_counter, "pregnant", 9), SetVariable("lexi.pregnant", True), Function(renpy.show, "lexi naked")]

        if persistent.gal_lexi.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_lexi.pubes", False), Function(lexi.set_flag, "pubes", False), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_lexi.pubes", True), Function(lexi.set_flag, "pubes", True), Function(renpy.show, "lexi naked")]

        null height 30

        if persistent.gal_lexi.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_lexi.piercing_clit", False), SetVariable("lexi.piercings.clit.pierced", False), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_lexi.piercing_clit", True), SetVariable("lexi.piercings.clit.pierced", True), Function(renpy.show, "lexi naked")]

        if persistent.gal_lexi.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_lexi.piercing_navel", False), SetVariable("lexi.piercings.navel.pierced", False), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_lexi.piercing_navel", True), SetVariable("lexi.piercings.navel.pierced", True), Function(renpy.show, "lexi naked")]

        if persistent.gal_lexi.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_lexi.piercing_nipples", False), SetVariable("lexi.piercings.nipples.pierced", False), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_lexi.piercing_nipples", True), SetVariable("lexi.piercings.nipples.pierced", True), Function(renpy.show, "lexi naked")]

        if persistent.gal_lexi.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_lexi.piercing_nose", False), SetVariable("lexi.piercings.nose.pierced", False), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_lexi.piercing_nose", True), SetVariable("lexi.piercings.nose.pierced", True), Function(renpy.show, "lexi naked")]

        if persistent.gal_lexi.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_lexi.piercing_tongue", False), SetVariable("lexi.piercings.tongue.pierced", False), Function(renpy.show, "lexi naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_lexi.piercing_tongue", True), SetVariable("lexi.piercings.tongue.pierced", True), Function(renpy.show, "lexi naked")]

label gal_minami_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_minami
    show minami naked
    call screen setup_minami
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_minami:
    python:
        if persistent.gal_minami.collared:
            minami.sub.max = 999
            minami.sub.val = 999
            minami.collared = True
        if persistent.gal_minami.pregnant:
            minami.set_counter("pregnant", 9)
            minami.pregnant = True
        if persistent.gal_minami.pubes:
            minami.set_flag("pubes", True)

        if persistent.gal_minami.piercing_clit:
            minami.piercings.clit.pierced = True
        if persistent.gal_minami.piercing_ears:
            minami.piercings.ears.pierced = True
        if persistent.gal_minami.piercing_eyebrow:
            minami.piercings.eyebrow.pierced = True
        if persistent.gal_minami.piercing_lips:
            minami.piercings.lips.pierced = True
        if persistent.gal_minami.piercing_navel:
            minami.piercings.navel.pierced = True
        if persistent.gal_minami.piercing_nipples:
            minami.piercings.nipples.pierced = True
        if persistent.gal_minami.piercing_nose:
            minami.piercings.nose.pierced = True
        if persistent.gal_minami.piercing_tongue:
            minami.piercings.tongue.pierced = True
    return

screen setup_minami():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_minami.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_minami.collared", False), SetVariable("minami.sub.max", 0), SetVariable("minami.sub.val", 0), SetVariable("minami.collared", False), Function(renpy.show, "minami naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_minami.collared", True), SetVariable("minami.sub.max", 999), SetVariable("minami.sub.val", 999), SetVariable("minami.collared", True), Function(renpy.show, "minami naked")]

        if persistent.gal_minami.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_minami.pregnant", False), Function(minami.unpreg), Function(renpy.show, "minami naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_minami.pregnant", True), Function(minami.set_counter, "pregnant", 9), SetVariable("minami.pregnant", True), Function(renpy.show, "minami naked")]

        if persistent.gal_minami.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_minami.pubes", False), Function(minami.set_flag, "pubes", False), Function(renpy.show, "minami naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_minami.pubes", True), Function(minami.set_flag, "pubes", True), Function(renpy.show, "minami naked")]

        null height 30

        if persistent.gal_minami.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_minami.piercing_clit", False), SetVariable("minami.piercings.clit.pierced", False), Function(renpy.show, "minami naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_minami.piercing_clit", True), SetVariable("minami.piercings.clit.pierced", True), Function(renpy.show, "minami naked")]

        if persistent.gal_minami.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_minami.piercing_navel", False), SetVariable("minami.piercings.navel.pierced", False), Function(renpy.show, "minami naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_minami.piercing_navel", True), SetVariable("minami.piercings.navel.pierced", True), Function(renpy.show, "minami naked")]

        if persistent.gal_minami.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_minami.piercing_nipples", False), SetVariable("minami.piercings.nipples.pierced", False), Function(renpy.show, "minami naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_minami.piercing_nipples", True), SetVariable("minami.piercings.nipples.pierced", True), Function(renpy.show, "minami naked")]

        if persistent.gal_minami.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_minami.piercing_nose", False), SetVariable("minami.piercings.nose.pierced", False), Function(renpy.show, "minami naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_minami.piercing_nose", True), SetVariable("minami.piercings.nose.pierced", True), Function(renpy.show, "minami naked")]

        if persistent.gal_minami.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_minami.piercing_tongue", False), SetVariable("minami.piercings.tongue.pierced", False), Function(renpy.show, "minami naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_minami.piercing_tongue", True), SetVariable("minami.piercings.tongue.pierced", True), Function(renpy.show, "minami naked")]

label gal_morgan_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_morgan
    show morgan naked
    call screen setup_morgan
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_morgan:
    python:
        if persistent.gal_morgan.collared:
            morgan.sub.max = 999
            morgan.sub.val = 999
            morgan.collared = True
        if persistent.gal_morgan.pregnant:
            morgan.set_counter("pregnant", 9)
            morgan.pregnant = True
        if persistent.gal_morgan.pubes:
            morgan.set_flag("pubes", True)

        if persistent.gal_morgan.piercing_clit:
            morgan.piercings.clit.pierced = True
        if persistent.gal_morgan.piercing_ears:
            morgan.piercings.ears.pierced = True
        if persistent.gal_morgan.piercing_eyebrow:
            morgan.piercings.eyebrow.pierced = True
        if persistent.gal_morgan.piercing_lips:
            morgan.piercings.lips.pierced = True
        if persistent.gal_morgan.piercing_navel:
            morgan.piercings.navel.pierced = True
        if persistent.gal_morgan.piercing_nipples:
            morgan.piercings.nipples.pierced = True
        if persistent.gal_morgan.piercing_nose:
            morgan.piercings.nose.pierced = True
        if persistent.gal_morgan.piercing_tongue:
            morgan.piercings.tongue.pierced = True
    return

screen setup_morgan():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_morgan.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_morgan.collared", False), SetVariable("morgan.sub.max", 0), SetVariable("morgan.sub.val", 0), SetVariable("morgan.collared", False), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_morgan.collared", True), SetVariable("morgan.sub.max", 999), SetVariable("morgan.sub.val", 999), SetVariable("morgan.collared", True), Function(renpy.show, "morgan naked")]

        if persistent.gal_morgan.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_morgan.pregnant", False), Function(morgan.unpreg), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_morgan.pregnant", True), Function(morgan.set_counter, "pregnant", 9), SetVariable("morgan.pregnant", True), Function(renpy.show, "morgan naked")]

        if persistent.gal_morgan.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_morgan.pubes", False), Function(morgan.set_flag, "pubes", False), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_morgan.pubes", True), Function(morgan.set_flag, "pubes", True), Function(renpy.show, "morgan naked")]

        null height 30

        if persistent.gal_morgan.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_morgan.piercing_clit", False), SetVariable("morgan.piercings.clit.pierced", False), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_morgan.piercing_clit", True), SetVariable("morgan.piercings.clit.pierced", True), Function(renpy.show, "morgan naked")]

        if persistent.gal_morgan.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_morgan.piercing_navel", False), SetVariable("morgan.piercings.navel.pierced", False), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_morgan.piercing_navel", True), SetVariable("morgan.piercings.navel.pierced", True), Function(renpy.show, "morgan naked")]

        if persistent.gal_morgan.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_morgan.piercing_nipples", False), SetVariable("morgan.piercings.nipples.pierced", False), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_morgan.piercing_nipples", True), SetVariable("morgan.piercings.nipples.pierced", True), Function(renpy.show, "morgan naked")]

        if persistent.gal_morgan.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_morgan.piercing_nose", False), SetVariable("morgan.piercings.nose.pierced", False), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_morgan.piercing_nose", True), SetVariable("morgan.piercings.nose.pierced", True), Function(renpy.show, "morgan naked")]

        if persistent.gal_morgan.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_morgan.piercing_tongue", False), SetVariable("morgan.piercings.tongue.pierced", False), Function(renpy.show, "morgan naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_morgan.piercing_tongue", True), SetVariable("morgan.piercings.tongue.pierced", True), Function(renpy.show, "morgan naked")]

label gal_palla_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_palla
    show palla naked
    call screen setup_palla
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_palla:
    python:
        if persistent.gal_palla.collared:
            palla.sub.max = 999
            palla.sub.val = 999
            palla.collared = True
        if persistent.gal_palla.pregnant:
            palla.set_counter("pregnant", 9)
            palla.pregnant = True
        if persistent.gal_palla.pubes:
            palla.set_flag("pubes", True)

        if persistent.gal_palla.piercing_clit:
            palla.piercings.clit.pierced = True
        if persistent.gal_palla.piercing_ears:
            palla.piercings.ears.pierced = True
        if persistent.gal_palla.piercing_eyebrow:
            palla.piercings.eyebrow.pierced = True
        if persistent.gal_palla.piercing_lips:
            palla.piercings.lips.pierced = True
        if persistent.gal_palla.piercing_navel:
            palla.piercings.navel.pierced = True
        if persistent.gal_palla.piercing_nipples:
            palla.piercings.nipples.pierced = True
        if persistent.gal_palla.piercing_nose:
            palla.piercings.nose.pierced = True
        if persistent.gal_palla.piercing_tongue:
            palla.piercings.tongue.pierced = True
    return

screen setup_palla():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_palla.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_palla.collared", False), SetVariable("palla.sub.max", 0), SetVariable("palla.sub.val", 0), SetVariable("palla.collared", False), Function(renpy.show, "palla naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_palla.collared", True), SetVariable("palla.sub.max", 999), SetVariable("palla.sub.val", 999), SetVariable("palla.collared", True), Function(renpy.show, "palla naked")]

        if persistent.gal_palla.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_palla.pregnant", False), Function(palla.unpreg), Function(renpy.show, "palla naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_palla.pregnant", True), Function(palla.set_counter, "pregnant", 9), SetVariable("palla.pregnant", True), Function(renpy.show, "palla naked")]

        if persistent.gal_palla.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_palla.pubes", False), Function(palla.set_flag, "pubes", False), Function(renpy.show, "palla naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_palla.pubes", True), Function(palla.set_flag, "pubes", True), Function(renpy.show, "palla naked")]

        null height 30

        if persistent.gal_palla.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_palla.piercing_clit", False), SetVariable("palla.piercings.clit.pierced", False), Function(renpy.show, "palla naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_palla.piercing_clit", True), SetVariable("palla.piercings.clit.pierced", True), Function(renpy.show, "palla naked")]

        if persistent.gal_palla.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_palla.piercing_navel", False), SetVariable("palla.piercings.navel.pierced", False), Function(renpy.show, "palla naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_palla.piercing_navel", True), SetVariable("palla.piercings.navel.pierced", True), Function(renpy.show, "palla naked")]

        if persistent.gal_palla.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_palla.piercing_nipples", False), SetVariable("palla.piercings.nipples.pierced", False), Function(renpy.show, "palla naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_palla.piercing_nipples", True), SetVariable("palla.piercings.nipples.pierced", True), Function(renpy.show, "palla naked")]

        if persistent.gal_palla.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_palla.piercing_nose", False), SetVariable("palla.piercings.nose.pierced", False), Function(renpy.show, "palla naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_palla.piercing_nose", True), SetVariable("palla.piercings.nose.pierced", True), Function(renpy.show, "palla naked")]

        if persistent.gal_palla.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_palla.piercing_tongue", False), SetVariable("palla.piercings.tongue.pierced", False), Function(renpy.show, "palla naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_palla.piercing_tongue", True), SetVariable("palla.piercings.tongue.pierced", True), Function(renpy.show, "palla naked")]

label gal_reona_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_reona
    show reona naked
    call screen setup_reona
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_reona:
    python:
        if persistent.gal_reona.collared:
            reona.sub.max = 999
            reona.sub.val = 999
            reona.collared = True
        if persistent.gal_reona.pregnant:
            reona.set_counter("pregnant", 9)
            reona.pregnant = True
        if persistent.gal_reona.pubes:
            reona.set_flag("pubes", True)

        if persistent.gal_reona.piercing_clit:
            reona.piercings.clit.pierced = True
        if persistent.gal_reona.piercing_ears:
            reona.piercings.ears.pierced = True
        if persistent.gal_reona.piercing_eyebrow:
            reona.piercings.eyebrow.pierced = True
        if persistent.gal_reona.piercing_lips:
            reona.piercings.lips.pierced = True
        if persistent.gal_reona.piercing_navel:
            reona.piercings.navel.pierced = True
        if persistent.gal_reona.piercing_nipples:
            reona.piercings.nipples.pierced = True
        if persistent.gal_reona.piercing_nose:
            reona.piercings.nose.pierced = True
        if persistent.gal_reona.piercing_tongue:
            reona.piercings.tongue.pierced = True
    return

screen setup_reona():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_reona.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_reona.collared", False), SetVariable("reona.sub.max", 0), SetVariable("reona.sub.val", 0), SetVariable("reona.collared", False), Function(renpy.show, "reona naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_reona.collared", True), SetVariable("reona.sub.max", 999), SetVariable("reona.sub.val", 999), SetVariable("reona.collared", True), Function(renpy.show, "reona naked")]

        if persistent.gal_reona.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_reona.pregnant", False), Function(reona.unpreg), Function(renpy.show, "reona naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_reona.pregnant", True), Function(reona.set_counter, "pregnant", 9), SetVariable("reona.pregnant", True), Function(renpy.show, "reona naked")]

        if persistent.gal_reona.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_reona.pubes", False), Function(reona.set_flag, "pubes", False), Function(renpy.show, "reona naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_reona.pubes", True), Function(reona.set_flag, "pubes", True), Function(renpy.show, "reona naked")]

        null height 30

        if persistent.gal_reona.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_reona.piercing_clit", False), SetVariable("reona.piercings.clit.pierced", False), Function(renpy.show, "reona naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_reona.piercing_clit", True), SetVariable("reona.piercings.clit.pierced", True), Function(renpy.show, "reona naked")]

        if persistent.gal_reona.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_reona.piercing_navel", False), SetVariable("reona.piercings.navel.pierced", False), Function(renpy.show, "reona naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_reona.piercing_navel", True), SetVariable("reona.piercings.navel.pierced", True), Function(renpy.show, "reona naked")]

        if persistent.gal_reona.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_reona.piercing_nipples", False), SetVariable("reona.piercings.nipples.pierced", False), Function(renpy.show, "reona naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_reona.piercing_nipples", True), SetVariable("reona.piercings.nipples.pierced", True), Function(renpy.show, "reona naked")]

        if persistent.gal_reona.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_reona.piercing_nose", False), SetVariable("reona.piercings.nose.pierced", False), Function(renpy.show, "reona naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_reona.piercing_nose", True), SetVariable("reona.piercings.nose.pierced", True), Function(renpy.show, "reona naked")]

        if persistent.gal_reona.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_reona.piercing_tongue", False), SetVariable("reona.piercings.tongue.pierced", False), Function(renpy.show, "reona naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_reona.piercing_tongue", True), SetVariable("reona.piercings.tongue.pierced", True), Function(renpy.show, "reona naked")]

label gal_samantha_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_samantha
    show samantha naked
    call screen setup_samantha
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_samantha:
    python:
        if persistent.gal_samantha.collared:
            samantha.sub.max = 999
            samantha.sub.val = 999
            samantha.collared = True
        if persistent.gal_samantha.pregnant:
            samantha.set_counter("pregnant", 9)
            samantha.pregnant = True
        if persistent.gal_samantha.pubes:
            samantha.set_flag("pubes", True)

        if persistent.gal_samantha.piercing_clit:
            samantha.piercings.clit.pierced = True
        if persistent.gal_samantha.piercing_ears:
            samantha.piercings.ears.pierced = True
        if persistent.gal_samantha.piercing_eyebrow:
            samantha.piercings.eyebrow.pierced = True
        if persistent.gal_samantha.piercing_lips:
            samantha.piercings.lips.pierced = True
        if persistent.gal_samantha.piercing_navel:
            samantha.piercings.navel.pierced = True
        if persistent.gal_samantha.piercing_nipples:
            samantha.piercings.nipples.pierced = True
        if persistent.gal_samantha.piercing_nose:
            samantha.piercings.nose.pierced = True
        if persistent.gal_samantha.piercing_tongue:
            samantha.piercings.tongue.pierced = True
    return

screen setup_samantha():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_samantha.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_samantha.collared", False), SetVariable("samantha.sub.max", 0), SetVariable("samantha.sub.val", 0), SetVariable("samantha.collared", False), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_samantha.collared", True), SetVariable("samantha.sub.max", 999), SetVariable("samantha.sub.val", 999), SetVariable("samantha.collared", True), Function(renpy.show, "samantha naked")]

        if persistent.gal_samantha.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_samantha.pregnant", False), Function(samantha.unpreg), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_samantha.pregnant", True), Function(samantha.set_counter, "pregnant", 9), SetVariable("samantha.pregnant", True), Function(renpy.show, "samantha naked")]

        if persistent.gal_samantha.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_samantha.pubes", False), Function(samantha.set_flag, "pubes", False), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_samantha.pubes", True), Function(samantha.set_flag, "pubes", True), Function(renpy.show, "samantha naked")]

        null height 30

        if persistent.gal_samantha.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_samantha.piercing_clit", False), SetVariable("samantha.piercings.clit.pierced", False), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_samantha.piercing_clit", True), SetVariable("samantha.piercings.clit.pierced", True), Function(renpy.show, "samantha naked")]

        if persistent.gal_samantha.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_samantha.piercing_navel", False), SetVariable("samantha.piercings.navel.pierced", False), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_samantha.piercing_navel", True), SetVariable("samantha.piercings.navel.pierced", True), Function(renpy.show, "samantha naked")]

        if persistent.gal_samantha.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_samantha.piercing_nipples", False), SetVariable("samantha.piercings.nipples.pierced", False), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_samantha.piercing_nipples", True), SetVariable("samantha.piercings.nipples.pierced", True), Function(renpy.show, "samantha naked")]

        if persistent.gal_samantha.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_samantha.piercing_nose", False), SetVariable("samantha.piercings.nose.pierced", False), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_samantha.piercing_nose", True), SetVariable("samantha.piercings.nose.pierced", True), Function(renpy.show, "samantha naked")]

        if persistent.gal_samantha.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_samantha.piercing_tongue", False), SetVariable("samantha.piercings.tongue.pierced", False), Function(renpy.show, "samantha naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_samantha.piercing_tongue", True), SetVariable("samantha.piercings.tongue.pierced", True), Function(renpy.show, "samantha naked")]

label gal_shiori_settings:
    call gallery_anonymous50000_setup_hero
    scene expression "gui/main/bg.png"
    call gal_setup_shiori
    show shiori naked
    call screen setup_shiori
    $ config.enter_replay_transition = Fade(0.5, 0.5, 0.5)
    $ config.exit_replay_transition = None
    $ renpy.end_replay()

label gal_setup_shiori:
    python:
        if persistent.gal_shiori.collared:
            shiori.sub.max = 999
            shiori.sub.val = 999
            shiori.collared = True
        if persistent.gal_shiori.pregnant:
            shiori.set_counter("pregnant", 9)
            shiori.pregnant = True
        if persistent.gal_shiori.pubes:
            shiori.set_flag("pubes", True)

        if persistent.gal_shiori.piercing_clit:
            shiori.piercings.clit.pierced = True
        if persistent.gal_shiori.piercing_ears:
            shiori.piercings.ears.pierced = True
        if persistent.gal_shiori.piercing_eyebrow:
            shiori.piercings.eyebrow.pierced = True
        if persistent.gal_shiori.piercing_lips:
            shiori.piercings.lips.pierced = True
        if persistent.gal_shiori.piercing_navel:
            shiori.piercings.navel.pierced = True
        if persistent.gal_shiori.piercing_nipples:
            shiori.piercings.nipples.pierced = True
        if persistent.gal_shiori.piercing_nose:
            shiori.piercings.nose.pierced = True
        if persistent.gal_shiori.piercing_tongue:
            shiori.piercings.tongue.pierced = True
    return

screen setup_shiori():
    tag menu

    frame style "cheats_title_frame":
        text "Change Your doll's appearance!  by Lain" style "cheats_title_frame_text"

    vbox:
        align (0.013, 0.08)
        style_prefix "cheats"
        xsize 250
        textbutton "Support me" action OpenURL("https://www.patreon.com/maimlain/overview") style "btn_text"
        text " "
        text " "
        textbutton "SAVE & EXIT" action Return() text_xalign 0.5

    vbox:
        align (0.9, 0.5)
        style_prefix "cheats"
        spacing 15
        xsize 250

        if persistent.gal_shiori.collared:
            textbutton "Collared: ON" action [SetVariable("persistent.gal_shiori.collared", False), SetVariable("shiori.sub.max", 0), SetVariable("shiori.sub.val", 0), SetVariable("shiori.collared", False), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Collared: OFF" action [SetVariable("persistent.gal_shiori.collared", True), SetVariable("shiori.sub.max", 999), SetVariable("shiori.sub.val", 999), SetVariable("shiori.collared", True), Function(renpy.show, "shiori naked")]

        if persistent.gal_shiori.pregnant:
            textbutton "Pregnant: ON" action [SetVariable("persistent.gal_shiori.pregnant", False), Function(shiori.unpreg), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Pregnant: OFF" action [SetVariable("persistent.gal_shiori.pregnant", True), Function(shiori.set_counter, "pregnant", 9), SetVariable("shiori.pregnant", True), Function(renpy.show, "shiori naked")]

        if persistent.gal_shiori.pubes:
            textbutton "Pubes: ON" action [SetVariable("persistent.gal_shiori.pubes", False), Function(shiori.set_flag, "pubes", False), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Pubes: OFF" action [SetVariable("persistent.gal_shiori.pubes", True), Function(shiori.set_flag, "pubes", True), Function(renpy.show, "shiori naked")]

        null height 30

        if persistent.gal_shiori.piercing_clit:
            textbutton "Piercing - Clit: ON" action [SetVariable("persistent.gal_shiori.piercing_clit", False), SetVariable("shiori.piercings.clit.pierced", False), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Piercing - Clit: OFF" action [SetVariable("persistent.gal_shiori.piercing_clit", True), SetVariable("shiori.piercings.clit.pierced", True), Function(renpy.show, "shiori naked")]

        if persistent.gal_shiori.piercing_navel:
            textbutton "Piercing - Navel: ON" action [SetVariable("persistent.gal_shiori.piercing_navel", False), SetVariable("shiori.piercings.navel.pierced", False), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Piercing - Navel: OFF" action [SetVariable("persistent.gal_shiori.piercing_navel", True), SetVariable("shiori.piercings.navel.pierced", True), Function(renpy.show, "shiori naked")]

        if persistent.gal_shiori.piercing_nipples:
            textbutton "Piercing - Nipples: ON" action [SetVariable("persistent.gal_shiori.piercing_nipples", False), SetVariable("shiori.piercings.nipples.pierced", False), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Piercing - Nipples: OFF" action [SetVariable("persistent.gal_shiori.piercing_nipples", True), SetVariable("shiori.piercings.nipples.pierced", True), Function(renpy.show, "shiori naked")]

        if persistent.gal_shiori.piercing_nose:
            textbutton "Piercing - Nose: ON" action [SetVariable("persistent.gal_shiori.piercing_nose", False), SetVariable("shiori.piercings.nose.pierced", False), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Piercing - Nose: OFF" action [SetVariable("persistent.gal_shiori.piercing_nose", True), SetVariable("shiori.piercings.nose.pierced", True), Function(renpy.show, "shiori naked")]

        if persistent.gal_shiori.piercing_tongue:
            textbutton "Piercing - Tongue: ON" action [SetVariable("persistent.gal_shiori.piercing_tongue", False), SetVariable("shiori.piercings.tongue.pierced", False), Function(renpy.show, "shiori naked")]
        else:
            textbutton "Piercing - Tongue: OFF" action [SetVariable("persistent.gal_shiori.piercing_tongue", True), SetVariable("shiori.piercings.tongue.pierced", True), Function(renpy.show, "shiori naked")]
