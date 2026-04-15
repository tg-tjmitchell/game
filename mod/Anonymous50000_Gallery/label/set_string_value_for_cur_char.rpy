label gallery_anonymous50000_set_string(display_name, var, char):
    image set_bg = "mod/images/gallery.webp"
    scene set_bg    # $ Anonymous50000_data_simplifier.setValueOfChar(char, var, renpy.input(display_name + " : "))
    $ Anonymous50000_data_simplifier.setValueOfChar(char, var, display_name)
    $ Anonymous50000_file_facade.saveJSON()
    call screen gallery_anonymous50000_settings_hero
    return

label samantha_fuck_date_doggy_mod:
    $ BLINDFOLD = ""
    $ BEADS = ""
    $ DILDO = ""
    $ CONDOM = False
    "I push myself up, sitting on the bed on my knees."
    mike.say "Come over here. Crawl up on the bed."
    samantha.say "Oooh, yes, sir, [hero.name]!"
    show expression f"samantha doggy nomike" with fade
    if randint(0, 1): #FACIAL and 
        "Shiny streaks of cum cling to her cheek; she drags her tongue across her lip and smiles."
        if samantha.piercings.tongue.worn and randint(0, 1):
            "Her stud taps her teeth as she tastes me."
        if samantha.flags.engaged and randint(0, 1):
            "She wipes a line with the back of her hand; the wedding ring smears a bright trail."
    "Samantha says, making her way to the middle of the mattress, palms running along the sides of the bed to get her bearings..."
    if samantha.flags.engaged: #and randint(0, 1):
        "Her wedding ring ticks softly on the headboard when she braces."
    samantha.say "I can guess what we're doing now!"
    if samantha.is_visibly_pregnant:
        "The way her belly and her tits accent her profile makes the submissive position all the more hot."
        if samantha.piercings.navel.worn: #and randint(0, 1):
            "Her navel jewel glints when she arches."
    if "anal_beads" in hero.inventory or "dildo" in hero.inventory or "blindfold" in hero.inventory:
        menu:
            "Use some toy":
                menu:
                    "Anal beads" if "anal_beads" in hero.inventory:
                        call samantha_date_fuck_beads
                    "Dildo" if "dildo" in hero.inventory:
                        call samantha_date_fuck_dildo
                    "Blindfold" if "blindfold" in hero.inventory:
                        call samantha_date_fuck_blindfold
            "Don't use toys":
                mike.say "You're probably right."
    else:
        mike.say "You're probably right."
    show expression f"samantha doggy out" with fade
    "I shuffle around her and soon face her from behind."
    mike.say "Always want to do it doggy style. You ever done it before?"
    samantha.say "For you, I'll do anything!"
    "She looks over her shoulder with that devoted smile she always has and nods quickly, grabbing the covers in her anticipation."
    "So, I go in, looming over her, my arms wrapping around her body."
    if samantha.is_visibly_pregnant:
        "I grab onto her tits, fondling them, squeezing them, letting the milk spill out and roll over my fingers and over her skin."
        if samantha.piercings.nipples.worn: #and randint(0, 1):
            "The nipples piercings press into my palms; milk beads around cool steel."
        "She gasps, pushing her chest out, her nipples hardening under my palms as I work my way over her."
        samantha.say "Aah, [hero.name] milk me... I'm so swollen!"
        "Once I am done with her tits, I slide my sticky and wet hand downward, drying myself off over her smooth and supple skin."
        "Soon, my palm finds its way over her pregnant body, and I swirl my hand over the mound I had made within her."
        "New life, created by me!"
        "The perfect biological achievement a man can accomplish, and within a mother who would do anything for me."
    menu:
        "Fuck her ass":
            "My cock rests between her asscheeks before I slide the length down between that crack of hers."
            show expression f"samantha doggy anal" with fade
            "She squeaks as my cock presses itself up against her hole."
            if samantha.flags.engaged: #and randint(0, 1):
                "Her wedding ring digs into the sheet when she clutches at it."
            samantha.say "Ah, [hero.name], my ass?"
            mike.say "Your ass is mine."
            samantha.say "Mmm, yes, you're right. It is yours. All of my body is. All for your pleasure!"
            "I take that pleasure, thrusting inside of her, spreading her apart as I fill her forbidden hole."
            if DILDO:
                menu:
                    "Take the vibrator out":
                        call samantha_date_fuck_dildo_out
                    "Don't":
                        pass
            show expression f"samantha doggy anal" with fade
            "I press up against her naked back, our bodies heated in our animalistic fucking."
            "This is for my own pleasure, but her groans underneath of my body prove that she too loves taking it up the ass, even if it is for my own desires."
            "She lifts her hips up, begging for more, and I give it, plunging deeper into her."
            call cum_reaction (samantha , 'anal', '0')
            if _return == "anal_inside":
                $ samantha.love += 1
                "With a few more thrusts, I soon find myself slamming up into her."
                if samantha.flags.nickname == "cupcake":
                    mike.say "I'm going to cum now, Cupcake."
                else:
                    mike.say "I'm going to cum now, Samantha."
                samantha.say "Oh, [hero.name], please!"
                show expression f"samantha doggy cumshot anal"
                "With a gasp, I soon find myself releasing, spurting out into her as I hold her down."
                "She's mine now, and she smiles, her cheek against the bed, drooling."
                "I pull out, her hole filled with my creamy goodness as I look over my conquest with a satisfied grin."
                show expression f"samantha doggy nomike"
            elif _return == "anal_outside":
                $ samantha.sub += 1
                show expression f"samantha doggy cumshot out"
                "Finding myself ready, I pull myself out, but I don't leave her with nothing."
                "When I release, I shoot off onto her lower back and her butt, making her glisten with my expulsions."
                if samantha.is_visibly_pregnant:
                    "After all, I've already conquered her inside, why not mark her outside?"
                show expression f"samantha doggy nomike asscum bodycum"
            $ samantha.flags.anal += 1
        "Fuck her pussy" if not DILDO:
            call check_condom_usage (samantha)
            if _return == False:
                return
            "Meanwhile, my cock rests between her asscheeks."
            if CONDOM:
                show expression f"samantha doggy condom"
            else:
                show expression f"samantha doggy"
            if samantha.piercings.clit.worn: #and randint(0, 1):
                "When I slide lower, a cool piercing kisses the crown of my cock and she jolts."
                "I slide the length down between those wonderful curves, soon finding her womanhood."
            "With a thrust, I take her, and she squeaks as I penetrate."
            "My chest presses up against her naked back, our bodies warming each other as I rut away like a wild animal."
            if BEADS:
                menu:
                    "Take the beads out":
                        call samantha_date_fuck_beads_out
                    "Don't":
                        pass
            if CONDOM:
                show expression "samantha doggy condom"
            else:
                show expression "samantha doggy"
            if samantha.flags.engaged: #and randint(0, 1):
                "Her wedding ring ticks against the sheet when she braces, flashing each time I drive in."
            elif samantha.piercings.navel.worn: #and randint(0, 1):
                "When her core tightens, the little jewel at her navel gives a quick twinkle."
            elif samantha.piercings.clit.worn: #and randint(0, 1):
                "A cool kiss of metal grazes my crown on every pass; she jolts and pushes back harder."
            elif samantha.piercings.nipples.worn: #and randint(0, 1):
                "Her nipple piercings sway when her breasts drag on the mattress; she gasps and arches."
            elif samantha.piercings.tongue.worn: #and randint(0, 1):
                "Her moan breaks on a soft click of her tongue piercing."
            "She lifts her hips against my body, grinding away as if she is in heat herself, and perhaps, in a way we are."
            if samantha.is_visibly_pregnant:
                "Which, for a pregnant woman, would make her quite the insatiable monster!"
            if samantha.is_visibly_pregnant: #and randint(0, 1):
                "I keep one palm under her belly when she rocks back; she melts into the support."
            "It has been a long time coming, and I'm glad I get to have her."
            call cum_reaction (samantha, 'vaginal', '0')
            if _return == "vaginal_condom":
                "With a few more thrusts, I soon find myself slamming up into her."
                if samantha.flags.nickname == "cupcake":
                    mike.say "I'm going to cum now, Cupcake."
                else:
                    mike.say "I'm going to cum now, Samantha."
                samantha.say "Oh, [hero.name], please!"
                show expression f"samantha doggy cumshot condom"
                "With a gasp, I soon find myself releasing, spurting out into the condom as I hold her down."
                if samantha.flags.engaged: #and randint(0, 1):
                    "Her wedding ring digs into the sheet as she clutches it through the aftershocks."
                "She's mine now, and she smiles, her cheek against the bed, drooling."
                "I pull out, the rubber filled with my creamy goodness as I look over my conquest with a satisfied grin."
                show expression f"samantha doggy nomike"
            elif _return == "vaginal_outside":
                if CONDOM:
                    show expression f"samantha doggy cumshot out condom"
                else:
                    show expression f"samantha doggy cumshot out"
                "Finding myself ready, I pull myself out, but I don't leave her with nothing."
                "When I release, I shoot off onto her lower back and her butt, making her glisten with my expulsions."
                if randint(0, 1): # FACIAL and
                    "Her cheek is still glossy from earlier; the new streaks make a wicked contrast with the shine on her face."
                elif samantha.flags.engaged: # and randint(0, 1):
                    "She wipes a line with the back of her hand; the wedding ring smears a pearly trail over her skin."
                if samantha.is_visibly_pregnant:
                    "After all, I've already conquered her inside, why not mark her outside?"
                show expression f"samantha doggy nomike asscum bodycum"
            elif _return == "vaginal_inside_pill":
                "With a few more thrusts, I soon find myself slamming up into her."
                if samantha.flags.nickname == "cupcake":
                    mike.say "I'm going to cum now, Cupcake."
                else:
                    mike.say "I'm going to cum now, Samantha."
                samantha.say "Oh, [hero.name], please!"
                show expression f"samantha doggy cumshot"
                "With a gasp, I soon find myself releasing, spurting out into her as I hold her down."
                if samantha.piercings.clit.worn: # and randint(0, 1):
                    "She shudders when the last pulse brushes her hood ring."
                "She's mine now, and she smiles, her cheek against the bed, drooling."
                "I pull out, her hole filled with my creamy goodness as I look over my conquest with a satisfied grin."
                show expression f"samantha doggy nomike"
            elif _return == "vaginal_inside_pregnant":
                "With a few more thrusts, I soon find myself slamming up into her."
                if samantha.flags.nickname == "cupcake":
                    mike.say "I'm going to cum now, Cupcake."
                else:
                    mike.say "I'm going to cum now, Samantha."
                samantha.say "Oh, [hero.name], please!"
                show expression f"samantha doggy cumshot"
                "With a gasp, I soon find myself releasing, spurting out into her as I hold her down."
                if samantha.is_visibly_pregnant and not samantha.flags.NPCpregnancy == "ryan" and randint(0, 1):
                    "I press my palm to her belly for a heartbeat; ours."
                elif samantha.flags.NPCpregnancy == "ryan": #and randint(0, 1):
                    "She breathes, 'steady,' and I keep her hips cradled until the tremor fades."
                "She's mine now, and she smiles, her cheek against the bed, drooling."
                "I pull out, her hole filled with my creamy goodness as I look over my conquest with a satisfied grin."
                show expression f"samantha doggy nomike"
            elif _return == "vaginal_inside_mad":
                "With a few more thrusts, I soon find myself slamming up into her."
                if samantha.flags.nickname == "cupcake":
                    mike.say "I'm going to cum now, Cupcake."
                else:
                    mike.say "I'm going to cum now, Samantha."
                samantha.say "Oh, [hero.name], please!"
                $ samantha.love -= 20
                show expression f"samantha doggy cumshot"
                samantha.say "Ugh...ugh...you...you came in me!"
                samantha.say "...you came inside of me!"
                $ samantha.impregnate()
                "I'm still in her when she says this."
                mike.say "What can I say...I wanted you to have something to remember me by!"
                "Sam surprises me by giving me a swift slap across the face and dragging herself out from under me."
                samantha.say "Asshole - it'd serve you right if you got me pregnant!"
                show expression f"samantha doggy nomike"
            elif _return == "vaginal_inside_happy":
                "With a few more thrusts, I soon find myself slamming up into her."
                if samantha.flags.nickname == "cupcake":
                    mike.say "I'm going to cum now, Cupcake."
                else:
                    mike.say "I'm going to cum now, Samantha."
                samantha.say "Oh, [hero.name], please!"
                show expression f"samantha doggy cumshot"
                "With a gasp, I soon find myself releasing, spurting out into her as I hold her down."
                if samantha.piercings.nipples.worn: # and randint(0, 1):
                    "Her piercings stand tight when she moans into the pillow."
                # "She's mine now, and she smiles, her cheek against the bed, drooling."
                $ samantha.impregnate()
                "I pull out, her hole filled with my creamy goodness as I look over my conquest with a satisfied grin."
                show expression f"samantha doggy nomike"
    "After holding onto her a bit, I whisper into her ear."
    mike.say "You like it when I take control?"
    samantha.say "Oh, I like it when you're happy!"
    return

label setmame_mod:
    $ bree.name = "Bree"
    $ store.bree_name = "Bree"
    $ persistent.last_mc_female_name = ("Bree", "Cheese")
    return

label heart_attack_mod:
    show bg street
    call mike_achievement_0
    call bluepill_achievement_1
    "I'm walking down the street today in a rare state of almost complete happiness."
    "Sure, there are things that could be going better for me right now."
    "But isn't that always going to be the case?"
    "Instead of thinking about negative stuff like that, I'm dwelling on the positives."
    "Like the fact that I'm seriously killing it in the bedroom."
    "I mean I'm really knocking the ladies dead with my performance between the sheets!"
    "And it's all because of one little blue pill."
    "Yeah, yeah - I know what you're thinking."
    "That stuff's supposed to be just for old men with limp dicks."
    "But why settle for being average when you can be so much more than that?"
    "And you should see the size of the smile it puts on my face."
    "It's almost as large as the one's I've been leaving on the faces of the girls I'm doing!"
    "My smile fades for a moment and my step falters as I feel a twinge in my chest." with hpunch
    "It's nothing really, just a twitch that leaves me a little shaken."
    "I put it down to being just one of those things."
    "And I stride on down the street, trying to put it out of my mind."
    "But the next twinge comes a few seconds later." with hpunch
    "And this one's much worse, impossible to ignore."
    show heart attack with hpunch
    "My hand clutches at my chest as another one hits, then another." with hpunch
    "There's a tingling sensation in my hands, and my head is getting light."
    "Then my knee's buckle under me, and I fall onto the ground."
    "I can't move, my heart feeling like it's going to explode in my chest."
    hide heart attack
    show heart attack at zoomAt (1.25, (-170,0))
    show layer master at blur(4)
    "My vision's getting blurry, going dark around the edges too."
    "People seem to be looking down at me from above."
    "But those could be spots clouding my eyes."
    show layer master at blur(8)
    "I don't know if the muffled sounds I can hear are the voices of those people." with dissolve
    "Or they could be the distant sounds of an ambulance siren."
    show layer master at blur(16), dark
    "All I know for sure is that everything's fading to black." with dissolve
    "There's nothing I can do to stop it."
    scene bg black
    "And now there's only black ..." with dissolve
    show harmony sad at zoomAt (1.25, (-170,0))
    "a tunnel ..."
    show layer master at blur(4)
    "a light ..."
    show harmony sad with hpunch
    "an angel enveloped in dazzling light ..."
    hide harmony sad
    "Harmony's looking at me in a weird way right now, shaking her head." with dissolve
    show bg street
    show harmony sad with hpunch
    "I mean, there's nothing wrong with her doing that, it's just the way she's doing it - you know?"
    "But then she lets out a sigh and slap my face."
    harmony.say "Okay, [hero.name]..."
    harmony.say "I guess, personally, I think you went a bit too far!"
    "And I nod at the same time, letting her know I'm cool with that."
    mike.say "Sorry, Harmony ..."
    mike.say "Please save me!"
    show harmony happy
    harmony.say "Well ... time to return!" with hpunch
    $ hero.flags.bluepills = 1
    show bg street
    mike.say "Was It All a Dream? ..."
    return

label s3x_ch4ng3_m3:
    if hero.gender == "female":
        $ heroname = "Mike"
        $ family_name = "Seeker"
        $ Person.find("mike").hide()
        $ bree.unhide()
        $ game.flags.female = 0
        $ shiori.flags.schedule = "default"
        $ hanna.flags.schedule = "default"
        $ harmony.flags.schedule = "default"
        if Person.find("mike"):
            $ mike.name = hero.name
            $ mike.family_name = hero.family_name
        if Person.find("minami"):
            $ minami.family_name = hero.family_name
        if Person.find("angela"):
            $ angela.family_name = hero.family_name
        $ store.mike_name = heroname
        $ hero_file = "ch/mike/person/mike.yml"
        $ persistent.last_mc_male_name = (heroname, family_name)
        if persistent.last_mc_female_name:
            $ store.bree_name = "Bree"
    else: # female mc
        $ heroname = "Bree"
        $ family_name = "Cheese"
        $ mike.unhide()
        $ Person.find("bree").hide()
        $ game.flags.female = 1
        $ shiori.flags.schedule = "stripclub"
        $ hanna.flags.schedule = "stripclub"
        $ harmony.flags.schedule = "stripclub"
        if Person.find("bree"):
            $ bree.name = hero.name
            $ bree.family_name = hero.family_name
        if Person.find("mike"):
            if Person.find("minami"):
                $ minami.family_name = mike.family_name
            if Person.find("angela"):
                $ angela.family_name = mike.family_name
        $ store.bree_name = heroname
        $ persistent.last_mc_female_name = (name, family_name)
        $ hero_file = "ch/bree/person/bree.yml"
        if persistent.last_mc_male_name:
            $ store.mike_name = "Mike"
    return
