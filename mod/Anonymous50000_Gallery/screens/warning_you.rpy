screen warning_gallery_Yo():
    zorder 50
    frame:
        background "gui/main/bg.png"
        add "ch/bree/st/bree_smartphone.webp" xalign 0.25 yalign 0.20
        add "ch/mike/st/mike_smartphone.webp" xalign 0.75 yalign 0.20
        vbox:
            xmaximum 960
            xalign 0.5
            yalign 0.7
            text "" size 24 outlines [(2, "#FF0000")] color "#ffffff" xalign 0.5
            text "Small warning!" size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "The gallery is in an experimental state." size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "You will encounter bugs and issues." size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "Reporting them will help us to improve the gallery :)" size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "" size 24 outlines [(2, "#FF0000")] color "#ffffff" xalign 0.5
            vbox:
                xalign 0.5
                textbutton "I understand" action [SetVariable("GALLERY_WARNING", True), Hide("warning_gallery"), ShowMenu("main_gallery")] style "main_menu_button"

screen warning_Anonymous50000_Gallery():
    zorder 50
    frame:
        background "gui/main/bg.png"
        add "ch/bree/st/bree_smartphone.webp" xalign 0.25 yalign 0.20
        add "ch/mike/st/mike_smartphone.webp" xalign 0.75 yalign 0.20
        vbox:
            xmaximum 960
            xalign 0.5
            yalign 0.7
            text "" size 24 outlines [(2, "#FF0000")] color "#ffffff" xalign 0.5
            text "Small warning!" size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "The gallery is in an experimental state." size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "You will encounter bugs and issues." size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "Reporting them will help us to improve the gallery :)" size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "" size 24 outlines [(2, "#FF0000")] color "#ffffff" xalign 0.5
            vbox:
                xalign 0.5
                textbutton "I understand" action [SetVariable("GALLERY_WARNING", True), Hide("warning_gallery"), ShowMenu("main_gallery")] style "main_menu_button"

screen warning_ntr():
    zorder 50
    frame:
        background "gui/main/bg.png"
        add "ch/bree/st/bree_smartphone.webp" xalign 0.25 yalign 0.20
        add "ch/mike/st/mike_smartphone.webp" xalign 0.75 yalign 0.20
        vbox:
            xmaximum 960
            xalign 0.5
            yalign 0.7
            text "" size 24 outlines [(2, "#FF0000")] color "#ffffff" xalign 0.5
            text "Small warning!" size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "Are you ready for NTR?." size 24 outlines [(1, "#FF0000")] color "#ffffff"
            text "" size 24 outlines [(2, "#FF0000")] color "#ffffff" xalign 0.5

          #  vbox:
          #      xalign 0.5
          #      textbutton "YES" action [SetVariable("NTR_WARNING", True), Hide("warning_gallery"), ShowMenu("main_gallery")] style "main_menu_button"
          #      textbutton "NO" action [SetVariable("NTR_WARNING", False), Hide("warning_gallery"), ShowMenu("main_gallery")] style "main_menu_button"

label bree_m41dg4m3r:
    # def cheat_maidgamer(owner):
    if bree.love.max < 80:
        $ bree.love.max = 100
        $ bree.sub.max = 100
    $ bree.love.val = 80
    $ bree.sub.val = 50
    $ hero.gain_item("zbox_360")
    $ hero.gain_skill("video_games")
    $ game.room = "livingroom"
    scene bg livingroom
    call bree_event_05
    $ bree.flags.forceLocation = (game.days_played, game.hour, game.room)
    "A few minutes later ... in the living room"
    $ game.room = "livingroom"
    scene bg livingroom
    call bree_event_03
    $ bree.flags.forceLocation = (game.days_played, game.hour, game.room)
    "When i finally think i can rest ..., i receive a call"
    $ game.room = "livingroom"
    scene bg livingroom
    call bree_event_04
    $ DONE["bree_event_03"] = game.days_played
    $ DONE["bree_event_04"] = game.days_played
    $ DONE["bree_event_05"] = game.days_played
    return

label m0rg4n_kl31o_loml:
    $ kleio.love.val = 20
    $ game.room = "cinema"
    scene bg cinema
    call kleio_event_01

    $ game.room = "cinema"
    "After the call ..., i see a person who seems familiar pass by ..."
    scene bg cinema
    call morgan_event_01
    $ DONE["kleio_event_01"] = game.days_played
    $ DONE["morgan_event_01"] = game.days_played
    return

label camila_sexy_1nspect0r:
    $ game.room = "cinema"
    scene bg cinema
    call camila_event_01
    $ DONE["camila_event_01"] = game.days_played
    return

label al3tt4_b0ss:
    $ hero.charm += 30
    $ game.room = "office"
    scene bg office
    call aletta_event_01
    $ DONE["aletta_event_01"] = game.days_played
    return

label al3tt4_s1d3:
    $ aletta.flags.sidestory += 1

    $ game.room = "office"
    scene bg office
    call aletta_event_04b
    $ DONE["aletta_event_04b"] = game.days_played
    return

label al3xis_s3lf:
    $ aletta.flags.sidestory += 1
    "Outcome: I didn't look for the coach and skip, I beat up the coach for Alexis!, gone"
    "or i convinced Alexis to report to the police..."
    $ game.room = "street"
    scene bg street
    call alexis_event_05
    $ DONE["alexis_event_05"] = game.days_played
    call alexis_ntr_conversation
    $ DONE["alexis_ntr_conversation"] = game.days_played
    call alexis_event_06
    $ DONE["alexis_event_06"] = game.days_played
    return

label am1_k1nk:
    $ game.room = "street"
    scene bg street
    call amy_kink_02_date
    $ DONE["amy_kink_02_date"] = game.days_played
    return

label kyl13_n0c0ps:
    $ game.room = "university"
    scene bg university
    call kylie_event_01
    $ DONE["kylie_event_01"] = game.days_played
    $ game.room = "university"
    scene bg university
    call kylie_event_02
    $ DONE["kylie_event_02"] = game.days_played
    $ game.room = "university"
    call kylie_start
    $ DONE["kylie_start"] = game.days_played
    return

label emm4_loml:
    $ game.room = "park"
    scene bg park
    "From Wikipedia: A dream girl is the girl you wanna spend the rest of your life with."
    "she s super beautiful and sweet. this girl you will grow to love almost instantly."
    "when ever your around her you get butterflies and wanna hold her so close to you and just listen to her heart beat sync with yours."
    call look_for_emma_park
    call emma_event_01
    $ DONE["emma_event_01"] = game.days_played
    $ game.room = "mall1"
    scene bg mall1
    call look_for_emma_mall
    $ game.room = "gym"
    scene bg gym
    call look_for_emma_gym
    $ game.room = "mall2"
    scene bg mall2
    call look_for_emma_mall
    $ game.room = "university"
    scene bg university
    call look_for_emma_university
    $ game.room = "street"
    scene bg street
    "after a long search I rely on Sam's help"
    menu:
        "Sam knocked":
            call samantha_event_A01
            
        "Samantha's wedding day":
            call samantha_event_B01
        "Skip":
            $ DONE["samantha_event_A01"] = game.days_played
    $ game.room = "bakery"
    scene bg bakery
    "by chance at the bakery I see Sam with..."
    call emma_event_02
    $ DONE["emma_event_02"] = game.days_played
    return

label k4t_n07hyr4:
    $ game.room = "coffeeshop"
    if bree.love.max < 200:
        $ bree.love.max = 200
    $ bree.love = 150
    scene bg coffeeshop
    call bree_event_11
    $ DONE["bree_event_11"] = game.days_played
    $ kat.unhide()
    $ kat.love = 20
    $ bree.flags.befriendKat = True
    $ game.room = "arcade"
    scene bg arcade
    call kat_event_01
    $ DONE["kat_event_01"] = game.days_played
    return

label t4m1ng_h4r3m:
    $ game.room = "gym"
    if ayesha.love.max < 200:
        $ ayesha.sub.max = 200
    $ ayesha.sub = 69
    $ ayesha.sexperience = 2
    if kylie.love.max < 200:
        $ kylie.sub.max = 200
    $ kylie.sub = 69
    $ kylie.yandere = 33
    $ kylie.sexperience = 0
    scene bg gym
    call kylie_attack_ayesha
    $ DONE["kylie_attack_ayesha"] = game.days_played
    $ Harem.join_by_name("taming", "ayesha", "kylie")
    return

label b4nd_h4r3m:
    $ game.room = "secondfloor"
    scene bg secondfloor
    call sasha_b_event_04
    $ DONE["sasha_b_event_04"] = game.days_played
    $ game.room = "livingroom"
    scene bg livingroom
    mike.say "I go to meet Anna, Kleio and Sasha for a 'hot coffee'"
    kleio.say "Do you want to get together with Anna and Sasha and have some fun?"
    anna.say "I'd love to."
    sasha.say "Let's go in my room"
    scene bg bedroom3
    mike.say "Altogether in Sasha's bedroom, all of us eagerly stripping off our clothes."
    scene bg livingroom
    call kleioannafoursome
    $ DONE["kleioannafoursome"] = game.days_played
    scene bg kitchen
    mike.say "I sneak up to serve breakfast when everyone wakes up, when..."
    scene bg livingroom
    if kleio.love.max < 200:
        $ kleio.love.max = 200
    $ kleio.love = 150
    $ kleio.lesbian = 9
    if anna.love.max < 200:
        $ anna.love.max = 200
    $ anna.love = 150
    $ anna.lesbian = 9
    call kleio_anna_showdown
    $ game.flags.band = 1
    $ DONE["kleio_anna_showdown"] = game.days_played
    $ Harem.join_by_name("band", "sasha", "kleio", "anna")
    # amy_join_band_harem
    # "conditions""band_harem_amy_event_08", "band_harem_amy_event_09", "band_harem_amy_event_10"anna, kleio, sasha .flags.amy_accepted >= 2
    return

label h0m3_h4r3m:
    $ game.room = "livingroom"
    scene bg livingroom
    call bree_sasha_convenient_store
    $ DONE["bree_sasha_convenient_store"] = game.days_played
    "After spending a few hours shopping in Rotorua we decided to..."
    if bree.sub < 25:
        $ bree.sub = 25
    if sasha.sub < 25:
        $ sasha.sub = 25
    if bree.lesbian < 9:
        $ bree.lesbian = 9
    if sasha.lesbian < 9:
        $ sasha.lesbian = 9
    scene bg livingroom with fade
    "Yet another lazy day finds me, lounging around the living room, spread across the couch and staring at the television screen blankly."
    "The girls are off doing something or another, the last I saw them in fact, [bree.name] was heading into Sasha's room as the two whispered about something."
    "I'm glad the two are getting along, they're very different but seem to like each other well enough at least."
    "It's only when my attention begins to drift idly back towards the television that I hear a door open and two sets of footsteps approaching."
    show bree sad at left5
    show sasha angry at right5
    with moveinright
    "Glad for the company, I turn to watch both Sasha and [bree.name] enter the room, although I quickly realise something here is very, very wrong."
    "Sasha looks furious, something or someone has clearly upset her greatly, while [bree.name] is a wreck, her eyes a crimson red, the telltale sign that she's just stopped crying."
    "I immediately snap to attention, standing up and quickly glancing between the two of them, wondering what they could have been talking about that devastated them so much."
    mike.say "What? What's wrong?"
    show sasha at center, zoomAt (1.25, (860, 840))
    "Sasha's glare is terrifying, and before she even opens her mouth, I clue into exactly why the two of them seem to be confronting me."
    sasha.say "How the hell did you think you'd get away with this?"
    mike.say "What? Get away with what?"
    "I feign ignorance in the desperate hope that I'm wrong."
    show bree at center, zoomAt (1.25, (420, 840))
    bree.say "Please don't lie. No more lying."
    "She's audibly on the verge of tears once more, practically biting herself to bide them away."
    sasha.say "You're sleeping with BOTH of us?"
    sasha.say "We live together, genius! Or did you forget?"
    sasha.say "Of course we're going to figure it out."
    mike.say "Oh. That."
    show sasha vangry at center, zoomAt (1.0, (860, 840)), startle
    sasha.say "Yes, 'THAT'! What the fuck were you thinking?"
    mike.say "I..."
    if "bree_preg_talk" in DONE and "sasha_preg_talk" in DONE:
        sasha.say "You even got us pregnant moron!"
        show bree cry
        "[bree.name]'s eyes are welling up with tears."
    elif "sasha_preg_talk" in DONE:
        sasha.say "You even got me pregnant moron!"
        show bree cry
        "[bree.name]'s eyes are welling up with tears."
    elif "bree_preg_talk" in DONE:
        sasha.say "You even got [bree.name] pregnant moron!"
        show bree cry
        "[bree.name]'s eyes are welling up with tears."
    show sasha normal
    "I see Sasha fingering the collar around her neck, a thoughtful look beginning to appear on her face."
    sasha.say "You know what, [bree.name] - when you think about it, this whole argument is pretty dumb!"
    show bree surprised
    "[bree.name] wrinkles her nose, as if puzzled by the statement."
    bree.say "Huh...what do you mean?"
    sasha.say "Well, why are we even discussing who [hero.name] chooses to have sex with?"
    sasha.say "Didn't we both agree to wear these collars as a sign that he's our Master?"
    show bree normal
    "Now it's [bree.name]'s turn to look down at her own collar in a thoughtful manner."
    bree.say "I...guess so..."
    sasha.say "So we can't go round picking and choosing when he's the Master and when he's not, can we?"
    sasha.say "He either is or he isn't."
    "[bree.name] nods slowly as the logic of Sasha's argument begins to dawn on her."
    bree.say "You're right, Sasha."
    bree.say "We shouldn't be getting mad at [hero.name]."
    bree.say "We should be happy that he's still keeping us as his slaves at all!"
    "A part of me can't actually believe what I've just heard."
    "Without my needing to utter a single word, [bree.name] and Sasha have thrashed it all out right in front of me."
    "And not only that, they've managed to come to just the conclusion that I would have hope for too!"
    "Before I can say a single word, they both turn to me with huge smiles on their faces."
    show sasha happy
    show bree happy
    if sasha.flags.mikeNickname == "master":
        sasha.say "We're sorry you had to hear that, Master."
    else:
        sasha.say "We're sorry you had to hear that, [hero.name]."
    bree.say "We REALLY are!"
    sasha.say "But of course, you can have as many girls as you want to."
    bree.say "Yeah, as many as you like."
    bree.say "But please - don't forget about us while you're out having fun!"
    mike.say "I'm sorry. I should have said something."
    mike.say "It's just I like you both."
    mike.say "I thought I'd be able to decide eventually, but the more time I spent with both of you, the harder it got to cut it off with one and."
    show bree cry
    bree.say "You should have just said something."
    bree.say "Are we the only ones?"
    menu:
        "Yes":
            mike.say "Yes! Of course you are."
            mike.say "I don't go around fucking everything I see."
            if Harem.find_by_name("band"):
                sasha.say "What about the band?"
                $ sasha.love -= 15
                $ bree.love -= 15
                if Harem.find(sasha, name='band'):
                    sasha.say "Come on..."
                else:
                    sasha.say "Oh yeah, they had a lot to tell me about you."
                mike.say "I, Right, and the band."
                bree.say "You can't keep lying about this stuff."
                mike.say "I know, I'm just..."
            elif sasha.flags.cheated:
                $ g = sasha.flags.cheated
                sasha.say "What about [g]?"
                $ sasha.love -= 15
                $ bree.love -= 15
                mike.say "I, Right, [g]."
                bree.say "You can't keep lying about this stuff."
                mike.say "I know, I'm just..."
            elif bree.flags.cheated:
                $ g = bree.flags.cheated
                bree.say "What about [g]?"
                $ sasha.love -= 15
                $ bree.love -= 15
                mike.say "I, Right, [g]."
                show sasha wtf
                sasha.say "Fucking manwhore..."
                mike.say "I know, I'm just..."
            else:
                sasha.say "You could have fooled me, jackass!"
                sasha.say "How the hell are we supposed to trust anything you say?"
                mike.say "I don't know. I really don't."
        "No":
            mike.say "You, No, you aren't the only ones."
            $ sasha.love -= 5
            $ bree.love -= 5
            sasha.say "Just how many people are you fucking?"
            mike.say "I-"
            show sasha annoyed
            sasha.say "Save it, I don't want to know actually."
            sasha.say "If you tell me, I feel like I'm going to throw up on you."
    mike.say "I fucked up, I know, but I'll do anything to make it up to the both of you."
    show bree sad
    bree.say "It isn't easy to build up shattered trust."
    show bree dazed
    mike.say "I know, but I'm going to try."
    mike.say "I don't expect you to forgive me, I don't know if I can forgive myself, but just know that the last thing I wanted was to hurt either of you."
    show sasha annoyed
    sasha.say "And you did a *great* job with that, well done."
    sasha.say "Really, just look at how happy the both of us are."
    "She's still clearly furious, but unless it was simply my wishful thinking talking, some of the edge seems to have slipped out of her words."
    "An awkward silence falls on the room. I've said my piece, tried my best, but now it's up to the girls to decide my metaphorical fate."
    show sasha angry
    "The two stare at me for a while, Sasha's glare terrifying while [bree.name]'s almost pathetic puppy dog eyes almost outright painful."
    "Eventually, the silence is unbearable, and I'm forced to break it."
    mike.say "So what now?"
    show sasha vangry
    sasha.say "I don't know."
    show bree sad
    bree.say "Neither do I."
    sasha.say "I should kick your ass for what you did."
    bree.say "I should just leave."
    mike.say "Yeah both of those would be fair."
    sasha.say "But."
    sasha.say "I don't *want* to go anywhere."
    if not bree.is_sex_slave:
        bree.say "You really hurt me, [hero.name]."
    elif bree.flags.mikeNickname == "daddy":
        bree.say "You really hurt me, Daddy."
    else:
        bree.say "You really hurt me, Master."
    bree.say "You betrayed my trust and it's going to take a long time to repair that."
    "I nod solemnly along to their words."
    bree.say "But I don't want to leave you either."
    show bree dazed
    mike.say "So...?"
    show sasha annoyed
    sasha.say "Sounds like you're in luck, [hero.name]."
    sasha.say "Neither of us are going anywhere. You'll have plenty of time to make it up to us."
    show bree surprised
    bree.say "So, are we just gonna share him?"
    sasha.say "Why not? Apparently we've already been doing so, and we've been happy enough."
    bree.say "Well, like, sure, but it's a little weird?"
    sasha.say "The only thing that's changed is we're being more honest with each other."
    show bree normal
    bree.say "Yeah Yeah! You're right."
    "I feel like I don't have any say in the situation anymore, with Sasha easily convincing [bree.name] to her side."
    "It isn't as though the outcome is a bad one for me though, so I just keep my mouth shut."
    show sasha normal
    sasha.say "Of course I'm right."
    sasha.say "So, [hero.name]. It looks like you're getting a second chance."
    bree.say "From like, both of us."
    show sasha vangry
    sasha.say "If you dare cheat on either of us again, it's over for good. You're lucky you're so charming."
    show sasha normal
    mike.say "Heh, I guess I am."
    mike.say "Never again, I swear."
    bree.say "Good! But like, you've still got a long way to go before things will be the same again."
    sasha.say "Damn right. I can't stress how much you need to make this up to us."
    mike.say "Anything I can do, I will."
    sasha.say "We'll think of something."
    sasha.say "In fact, we'll do that right now. [bree.name], come on."
    hide sasha with moveoutright
    bree.say "Now? Well like, sure I guess!"
    show bree at center, zoomAt (1.25, (640, 840)) with move
    if not bree.is_sex_slave:
        bree.say "Um, I'm glad we're going to work this out, [hero.name]."
    elif bree.flags.mikeNickname == "daddy":
        bree.say "Um, I'm glad we're going to work this out, Daddy."
    else:
        bree.say "Um, I'm glad we're going to work this out, Master."
    bree.say "It might be hard, but I do really like you, just please not again?"
    mike.say "Of course not."
    bree.say "I'll just have to try and trust you then! See you later!"
    hide bree with moveoutright
    "With a wave, [bree.name] turns and rushes off down the corridor that Sasha escaped down, the two headed into one of their bedrooms and quickly filling the hallway with hushed voices."
    "Try as I might, I can't figure out what they're saying to one another, and eventually decide it's probably better that way."
    "My heart pounding, I'm frozen in place for a little while, wondering just how I'd managed to pull off not only cheating on two girls with one another, but having them find out and both agree to stay with me anyway."
    "Both relieved, and curious about what might be just around the corner in my relationship with the two, I get back to my day, trying to ignore the incessant whispering from behind their closed doors."
    $ DONE["bree_sasha_showdown"] = game.days_played
    $ game.flags.minamirefusedinhomeharem = False
    $ game.flags.breerefusedminami = False
    $ game.flags.breeacceptminami = False
    $ game.flags.shasharefusedminami = False
    $ game.flags.sashaacceptminami = False
    if bree.sub < 50:
        $ bree.sub = 50
    if sasha.sub < 50:
        $ sasha.sub = 50
    "after taking courage, I introduce the other girls starting with minami"
    call bree_sasha_request
    $ DONE["bree_sasha_request"] = game.days_played
    "After introducing Minami it's time to introduce Samantha"
    call introduce_sam_to_girls
    $ DONE["introduce_sam_to_girls"] = game.days_played
    "Lastly we invite Lexi"
    call lexi_moving_in
    if bree.sexperience < 1:
        $ bree.sexperience = 1
    if sasha.sexperience < 1:
        $ sasha.sexperience = 1
    $ DONE["lexi_moving_in"] = game.days_played
    $ Harem.join_by_name("home", "bree", "sasha", "samantha", "lexi", "minami")
    return

label kylie_trial_2_mod:
    scene bg livingroom at blur(8), dark
    show kylie yandere knife at center, zoomAt (1.2, (640, 800))
    show kylie at center, traveling (1.75, 1.0, (640, 1200))
    pause 1.0
    scene bg livingroom with dissolve
    "I'm all dressed up in what I hope is a respectable-looking suit."
    "I've been over what I have to say in my head more than a hundred times."
    "And I keep telling myself that all I have to do is tell the truth."
    "But still I'm sweating like crazy and feeling like a bag of nerves."
    "So when they finally call me to the stand, I almost jump out of my skin!"
    show kylie trial witness at center, zoomAt(1.5,(940,1075)) with fade
    "I walk to the witness stand, trying to keep my gaze ahead of me."
    "Most of the time I've been in the courtroom, I was staring at the floor."
    "And a good deal of what's been said just went right over my head."
    "But now I find myself looking up for the first time."
    show kylie trial witness at center, traveling(1.85, 2.0,(240,1275))
    "And when I do so, it's straight into Kylie's eyes."
    "The sight of her sitting there hits me like a punch on the jaw."
    "Instantly I'm back in the room on the night of the murder."
    "Part of me is expecting her to jump out of her seat and run at me."
    "For her to attack me with that damn box-cutter, just like she did poor [bree.name] and Sasha!"
    "But instead she just sits there, staring at me with an oddly calm look on her face."
    "It's only as I climb into the witness stand and sit down that it begins to make sense to me."
    "Of course Kylie's insane, as crazy as a box of fucking frogs."
    "But she's not sitting in your own shit crazy."
    "More like cold and calculating crazy."
    "She's obviously doing the best she can to make herself look calm and sane."
    "For a moment I'm sure that it can't work."
    "But then I realise that it almost worked on me just now."
    "If I didn't know what she'd done, I'd have been none the wiser."
    "I'd have just walked into the court and wondered why the hell she was sitting in the dock!"
    "Kylie smiles as soon as our eyes meet."
    "Like we're old friends bumping into each other in the street."
    "But all I can see is the same look she had on her face that night."
    "Judge Clooney" "Ahem..."
    hide kylie
    show kylie trial witness
    with hpunch
    "It's only when I hear the judge cough that I snap out of it."
    "And I realise that Kylie's frozen me to the spot with her stare."
    "I force myself to look away and hurry into the witness stand."
    "Someone offers me a copy of the bible."
    "And I put my hand on it like I'm on autopilot."
    "Judge Clooney" "Do you swear to tell the truth..."
    "Judge Clooney" "The whole truth..."
    "Judge Clooney" "And nothing but the truth?"
    mike.say "I..."
    mike.say "I do."
    "The judge nods, and the questioning begins in earnest."
    "Once we're into it, things go pretty much as you'd expect."
    "The lawyer defending Kylie tries to make me admit that she's disturbed."
    "But that she really didn't know what she was doing that night."
    "And the lawyer for the prosecution wants me to say that she's a cold-blooded killer."
    "That she's using the notion of being crazy to hide the fact she knew what she was doing."
    "The truth is that the pair of them are driving ME crazy!"
    "They both want me to say exactly what'll make their case."
    "But the one thing that they manage to do is make me actually think for myself."
    "And for the first time, I know that I'm weighing it all up in my head."
    "So as soon as I get the chance, I decide to speak up for myself."
    menu:
        "Protest Kylie's innocence (innocent)":
            "I don't know if it was that last look from Kylie that did it."
            "Or of I knew that I felt this way about her the whole time."
            "But either way, I just know that she's the victim in all of this."
            mike.say "Your honour..."
            mike.say "What Kylie did was a terrible thing."
            mike.say "But I truly believe that she couldn't help herself."
            mike.say "And that she didn't know it was wrong."
            "I can hear gasps from the people watching in the public gallery."
            "And I know that some of the victim's relatives must be sitting out there."
            "But I try to ignore that thought and press on."
            mike.say "Kylie's spent her entire life not being listened to."
            mike.say "Her entire life not being helped."
            mike.say "I think it's time that changed."
            mike.say "She's as much a victim here as the person that was killed!"
            $ kylie.flags.trial_verdict = "innocent"
        "Plead Kylie's insanity (crazy)":
            "I don't know if it was that last look from Kylie that did it."
            "Or of I knew that I felt this way about her the whole time."
            "But either way, I just know that Kylie needs to be somewhere safe and secure."
            "Somewhere she can't hurt anyone else, or herself."
            mike.say "Your honour..."
            mike.say "What Kylie did was a terrible thing."
            mike.say "But I truly believe that she can change."
            "I can hear gasps from the people watching in the public gallery."
            "And I know that some of the victim's relatives must be sitting out there."
            "But I try to ignore that thought and press on."
            mike.say "With the right help, I think she'll come to understand her crimes."
            mike.say "Sure, you're going to want to lock her away for the rest of her life."
            mike.say "But if she's executed, then the life of the person she killed means nothing."
            $ kylie.flags.trial_verdict = "crazy"
        "Describe Kylie as a cold-blooded killer (guilty)":
            "I don't know if it was that last look from Kylie that did it."
            "Or of I knew that I felt this way about her the whole time."
            "But either way, I just know that she's a monster."
            "And that she needs to be punished for what she did."
            mike.say "Your honour..."
            mike.say "What Kylie did was a terrible thing."
            mike.say "And I truly believe that she knew what she was doing that night."
            "I can hear gasps from the people watching in the public gallery."
            "And I know that some of the Kylie's relatives must be sitting out there."
            "Maybe Alexis is amongst them too."
            "But I try to ignore that thought and press on."
            mike.say "There's only one way that things can be put right."
            mike.say "There has to be a balance."
            mike.say "A life for a life."
            mike.say "I'm pleading with you..."
            show kylie trial witness cry with hpunch
            mike.say "SEND THAT PSYCHO BITCH TO THE CHAIR!"
            $ kylie.flags.trial_verdict = "guilty"
    "The next thing I know, there's someone ushering me out of the witness stand."
    "Which I guess means that the judge has heard all they want to from me."
    "So now all I can do is go back to my seat and wait to see what happens."
    "There's some more legal wrangling from both sides."
    "But I find it hard to follow any of it as I'm lost in my own thoughts."
    play sound ["<from 0 to 0.3>sd/judge_hammer.ogg", "<from 0 to 0.3>sd/judge_hammer.ogg", "<from 0 to 0.3>sd/judge_hammer.ogg"]
    "What does catch my attention though, is when the judge hammers down his gavel."
    hide kylie
    show kylie trial witness at center, zoomAt(1.9,(680,1360))
    with fade
    "Judge Clooney" "I've heard the arguments from both sides."
    "Judge Clooney" "And now it's time for me to render my verdict..."
    "Everyone in the courtroom falls silent at this."
    "And it feels like everyone holds their breath too."
    "All waiting to hear what the judge says next."
    if kylie.flags.trial_verdict == "innocent":
        "Judge Clooney" "It is my passionate belief that this woman is mentally ill."
        "Judge Clooney" "And that she could therefore not have been responsible for her crimes."
        "Upon hearing this, the public gallery erupts."
        "I can hear people hurling abuse and calling for justice."
        "But the judge just ignores them and carries on with his verdict."
        "Judge Clooney" "I am requiring the defendant to undergo psychological assessment."
        "Judge Clooney" "And she will be required to submit to strenuous supervision."
        "Judge Clooney" "But there will be no custodial sentence."
        "Judge Clooney" "And she will be free to leave custody once the trial is over."
        play sound "sd/judge_hammer.ogg"
        "The judge hammers down his gavel again, making it official."
        "There's still the sound of protests in the background."
        "But all I feel is an immense sense of relief."
        "Feeling like I'm being watched, I look up."
        hide kylie
        show kylie trial witness
        with fade
        "And it's then that I see Kylie staring at me across the courtroom."
        "She smiles and then holds up her hands in the shape of a heart."
        "And despite everything that's happened, I feel mine start to beat faster!"
        $ kylie.flags.schedule = "default"
        $ kylie.flags.nodate = False
        $ kylie.flags.noproposedate = False
    elif kylie.flags.trial_verdict == "crazy":
        "Judge Clooney" "It is my passionate belief that this woman is mentally ill."
        "Judge Clooney" "And that she could therefore not have been responsible for her crimes."
        "Upon hearing this, the public gallery erupts."
        "I can hear people hurling abuse and calling for justice."
        "But the judge just ignores them and carries on with his verdict."
        "Judge Clooney" "I am requiring the defendant to undergo psychological assessment."
        "Judge Clooney" "But based on the danger that she poses, she will not be released from custody."
        "Judge Clooney" "Instead she will be sentenced to a minimum of ten years."
        "Judge Clooney" "Which will be served in a high-security mental facility."
        play sound "sd/judge_hammer.ogg"
        "The judge hammers down his gavel again, making it official."
        "And most of the sounds of protest are replaced by cheers of approval."
        "But all I feel is an immense sense of relief."
        "Feeling like I'm being watched, I look up."
        hide kylie
        show kylie trial witness
        with fade
        "And it's then that I see Kylie staring at me across the courtroom."
        "Her face is unreadable, almost bereft of emotion."
        "And she keeps on staring at me like that as she's lead away."
    elif kylie.flags.trial_verdict == "guilty" or kylie.flags.trial_verdict == "tried_but_guilty":
        "Judge Clooney" "It is my passionate belief that this woman is mentally ill."
        "Judge Clooney" "But also that this did not prevent her knowing what she was doing."
        "Judge Clooney" "I am convinced that she was fully aware of her crimes when committing them."
        "Upon hearing this, the public gallery erupts."
        "I can hear people hurling abuse and calling for justice."
        "But the judge just ignores them and carries on with his verdict."
        "Judge Clooney" "Under such circumstances, there can be only one verdict."
        "Judge Clooney" "Much as it pains me to invoke this punishment..."
        "Judge Clooney" "I rule that the defendant be taken from here to a place of execution."
        "Judge Clooney" "That she be put to death using the electric chair."
        play sound "sd/judge_hammer.ogg"
        "The judge hammers down his gavel again, making it official."
        "And most of the sounds of protest are replaced by cheers of approval."
        "But all I feel is an immense sense of relief."
        hide kylie
        show kylie trial witness
        with fade
        "Feeling like I'm being watched, I look up."
        "And it's then that I see Kylie staring at me across the courtroom."
        "Her face is unreadable, almost bereft of emotion."
        "And she keeps on staring at me like that as she's lead away."
        $ kylie.flags.engagedmike = False
        $ kylie.flags.nopropose = True
        $ kylie.flags.nopreg = True
        menu:
            "Life imprisonment":
                "Maybe I could have done more to help her during the trial..."
                "I should have prepare a speech, study law, and for what it's worth, wear better clothes..."
            "Attend Kylie's execution":
                call kylie_trial_3
    scene bg black with dissolve
    return

#init python: posts/17619399 Shay Cormac button idea no dialog -> Jul 24, 2025 -> #43,258 # Last edited: Jul 28, 2025
#ZuiyoMaru said: -> Is the mind control incorrectly tagged, or is there actual mind control in this game? 
#There's hypnosis. It's unlocked through a book you get after reaching Charm 100. It allows adjusting girls' stats (with one funny reaction from Kylie) but nothing else.
# On a different subject...    # I've added a tiny "soft mod" (see attachment), to facilitate "toggling" Kylie in and out of prison.
# Simply go to the porch (in the house) and use the "Kylie" button to either get her out of prison or put her back in.
# (I used the porch so the button doesn't get in the way of regular gameplay, since the porch is seldom used, but it can be placed elsewhere).
#Spoiler: Details    #I could've done a better job of it, but I have no idea what I'm doing so...
# I tested it a little, although not through normal gameplay, so if you spot any issues I will be interested in knowing, didn't have the spare time to test it under standard use.
# I was also tempted to add more dialogue to the interaction, and requirements for immersion, but I felt like it wasn't my place.
# The toggle becomes available once Kylie is behind bars, and Camilla's first event is done (to avoid soft-locking it).
# It can be toggled once a day (for mild immersion), but do remember that Kylie has a specific event which upon triggering will make her disappearfor 1-7 days, in which case she can't be sent back to prison until she appears again.
# Additionally, if Kylie was part of the Taming harem before getting locked up (unlike getting her out through a trial for murder) this toggle will allow her to resume normal harem activities, since she can'tjoin the harem afterwards due to her raping the hero which counts as sex and thus she fails to meet the criteria. This should work assuming you at least went on one harem date before getting her locked up, but doreport if it doesn't, haven't tested.
# Furthermore, (unlike the standard trial release), the toggle will allow her to again resume her voyeur fetish with Alexis, but again, not tested, not guaranteed, report if it doesn't.
#edit: Modified the toggle. New version should adjust the progress tracker as well.
#Attachments _00_Kylie_Toggle_v2.rpy 2.6 KB
#    Activity(**{
#    #    "name": "kylie_released_prison",
#    #    "display_name": "Release the \"Kraken\"",
#    #    "rooms": "house",
#    #    "conditions": [
#    #    #    HeroTarget(
#    #    #    #    MinStat("energy", 0),
#    #    #    #    MinStat("hunger", 0),
#    #    #    #    MinStat("grooming", 0),
#    #    #    #    MinStat("fun", 0),
#    #    #    #    ),
#    #    #    PersonTarget(kylie,
#    #    #    #    IsFlag("schedule", "jail"),
#    #    #    #    Not(IsFlag("bureaucracy")),
#    #    #    #    Not(IsHidden()),
#    #    #    #    ),
#    #    #    PersonTarget(camila,
#    #    #    #    Not(IsHidden()),
#    #    #    #    ),
#    #    #    ],
#    #    "label": "kylie_released_prison",
#    #    "icon": "kylie",
#    #    "do_once": False,
#    #    "once_day": True,
#    #    "duration": 0,
#    #    "order": 1,
#    #    })

#    Activity(**{
#    #    "name": "kylie_back_prison",
#    #    "display_name": "Send Kylie back behind bars",
#    #    "rooms": "house",
#    #    "conditions": [
#    #    #    HeroTarget(
#    #    #    #    MinStat("energy", 0),
#    #    #    #    MinStat("hunger", 0),
#    #    #    #    MinStat("grooming", 0),
#    #    #    #    MinStat("fun", 0),
#    #    #    #    ),
#    #    #    IsDone("kylie_released_prison"),
#    #    #    PersonTarget(kylie,
#    #    #    #    IsFlag("schedule", "default"),
#    #    #    #    Not(IsFlag("bureaucracy")),
#    #    #    #    Not(IsHidden()),
#    #    #    #    ),
#    #    #    PersonTarget(camila,
#    #    #    #    Not(IsHidden()),
#    #    #    #    ),
#    #    #    ],
#    #    "label": "kylie_back_prison",
#    #    "icon": "kylie",
#    #    "do_once": False,
#    #    "once_day": True,
#    #    "duration": 0,
#    #    "order": 1,
#    #    })

#label kylie_released_prison:
#    "I will text Camila to get Kylie out of prison"
#    $ kylie.flags.schedule = "default"
#    $ kylie.flags.nodate = False
#    $ kylie.flags.noproposedate = False
#    $ kylie.flags.arrest = False
#    if game.flags.tamingDatesNumber >= 1:
#    #    $ Harem.join_by_name("taming", "kylie")
#    $ kylie.flags.bureaucracy = TemporaryFlag(True, 1)
#    return

#label kylie_back_prison:
#    "Time to put this cat back in the bag"
#    $ kylie.flags.schedule = "jail"
#    $ kylie.flags.nodate = True
#    $ kylie.flags.noproposedate = True
#    $ kylie.flags.arrest = True
#    $ Harem.leave_by_name("taming", "kylie")
#    $ hero.calendar.find_and_remove(girl="kylie")
#    $ kylie.flags.bureaucracy = TemporaryFlag(True, 1)
#    return
