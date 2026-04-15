init python:
    Event(**{
    "name": "ayesha_hottub_sex_male",
    "label": "ayesha_hottub_sex_male",
    "conditions": [
        HeroTarget(
            IsGender("male"),
            IsActivity("date_hot_tub_home")),
        PersonTarget(ayesha,
            OnDate(),
            MinStat("love", 100),
            MinStat("sexperience", 1),
            ),
        ],
    "priority": 500,
    "do_once": False,
    "once_day": True,
    "duration": 1,
    })

label ayesha_hottub_sex_male:
    $ game.active_date.clothes = "swimsuit"
    $ CONDOM = False
    show bg pool
    "I'm already sitting in the hot-tub, enjoying the warmth of the water as I wait for Ayesha to join me."
    show ayesha swimsuit
    "And when she walks out in swimsuit, I can't help staring at the sight of her out of sheer admiration."
    "Every inch of Ayesha's body moves in a hypnotic fashion as she strides up to the edge of the tub."
    "And as she climbs in, I get to see the her sleek muscles flex and flow, already getting me hard."
    "But Ayesha lowers herself into the water on the other side of the tub, I see her wince just a little."
    hide ayesha
    show hottub ayesha
    with fade
    ayesha.say "Ah..."
    ayesha.say "Mmm..."
    ayesha.say "That's better!"
    "Concerned at the discomfort she seems to be showing, I question Ayesha almost instantly."
    mike.say "Ayesha, what's the matter?"
    mike.say "Are you feeling okay?"
    "Ayesha looks at me and smiles, shaking her head as if it were nothing."
    ayesha.say "I'm just a little sore, [hero.name], that's all."
    ayesha.say "I think I pulled something and picked up a few bruises the other day."
    ayesha.say "Just the usual stuff that you get when you're sparring."
    "I nod at this, trying to take Ayesha's reassurance at face value."
    "But hard as I try, it doesn't seem to make me feel any less concerned."
    "Sure, I know she's one tough girl, likely ten times as tough as I am."
    "Yet all the same, I really care for her."
    "And I hate to see her even the smallest amount of pain."
    mike.say "Well, the water should help with that."
    mike.say "But how about you let me give you a bit of a rub, huh?"
    mike.say "I know enough to massage you without making things worse!"
    "Ayesha smiles slowly and nods in an equally languid manner."
    "I can see that the warmth of the water and the bubbles are already having an effect."
    "She seems less tense and tender than she was when she first climbed in."
    "And now the idea of a massage is all the more appealing."
    ayesha.say "Hmm..."
    ayesha.say "You know what, that sounds pretty good!"
    ayesha.say "Come over here and show me what you got..."
    "I move through the water to where Ayesha's lounging on the other side of the tub."
    "She watches me as I come closer, raising her eyebrows in anticipation."
    mike.say "Don't worry, Ayesha."
    mike.say "I promise I'll be gentle."
    ayesha.say "Don't worry about being gentle, [hero.name]."
    ayesha.say "Just worry about making it feel good!"
    "I nod eagerly as I reach out and begin to rub the muscles of Ayesha's shoulders."
    "Usually she's firm to the touch, her body being athletic and toned."
    "But today she lacks the usual suppleness that goes along with it."
    "Ayesha's muscles feel like rocks, rather than the pleasant coils I remember."
    "And it's a real effort to work away at them with my fingers and thumbs."
    "All the same, I set to the task with determination."
    "Which means that pretty soon they start to loosen, almost melting at my efforts."
    "Ayesha leans back against the edge of the tub as my hands travel ever lower."
    "It's as if she's sinking further down in the water as I go!"
    "This means that by the time I'm working on her stomach muscles, Ayesha's almost on her back."
    ayesha.say "Ah..."
    ayesha.say "[hero.name]..."
    ayesha.say "That IS good!"
    ayesha.say "But now I'm really tense down there..."
    "I follow Ayesha's eyes down as she looks between her legs."
    "And when she looks back up again, I see her wink and smile."
    "She bites her lip a little, looking like she's almost embarrassed to ask."
    "But I don't need to have what she wants spelled out."
    hide ayesha
    show hottub sex male ayesha outside
    "And so I nod as I pull off my trunks and lower myself down onto her."
    "Ayesha sighs as she feels my already stiff cock between her legs."
    call ayesha_dick_reactions from _call_ayesha_dick_reactions_1
    "Then she moans as I aim for her pussy and begin to stroke it against her lips."
    "It seems that her muscles weren't the only thing that I loosened up."
    show hottub sex male ayesha inside
    "As there's almost no resistance as I push inside of her."
    "Instead Ayesha almost purrs as I sink all the way in."
    ayesha.say "Oh yeah..."
    ayesha.say "That's what I want!"
    "I go slowly, enjoying the way that she's melting under at my touch."
    "And Ayesha responds in kind, happy to lie back and let me have my way."
    "Now I can feel the familiar supple feeling returning to her body."
    "Even the muscles that are squeezing my cock feel loose and lazy."
    "But somehow Ayesha's so well built that she still fits me like a glove!"
    "It feels better with every thrust that I make into Ayesha!"
    "And her cries of pleasure seem to become more intense at the same time."
    "By now she's holding onto the sides of the tub with both hands."
    "Yet the rest of her body is floating in the water as I move in and out of her."
    "Ayesha's head flops backwards as she surrenders to the moment."
    "And I can feel that I'm about to surrender in a moment too!"
    call cum_reaction (ayesha, "vaginal", 1) from _call_cum_reaction_40
    if _return == "vaginal_outside":
        "Staring down at the muscles of Ayesha's flat, tight stomach, I pull out of her."
        show hottub sex male ayesha outside
        "My cock slides from her pussy in one smooth motion."
        "And then it bobs up from beneath the water a second later."
        show hottub sex male ayesha cumshot with vpunch
        $ ayesha.sub += 1
        "Ayesha moans from the sensation as I shoot my load over her."
        with vpunch
        "It rains down on her breasts and stomach, painting them with sticky, white stripes."
        with vpunch
        "All the while, Ayesha pants and stares up at me."
        "Her eyes wide and her cheeks flushed a bright shade of red."
    else:
        "I push as far into Ayesha as I can go and hold it there."
        "Only now do I start to feel the sensation of her muscles twitching."
        "As if the strength is finally returning to them, she squeezes me tightly."
        "Which is all I need to be pushed over the edge."
        show hottub sex male ayesha cumshot with vpunch
        $ ayesha.love += 1
        "I shoot my entire load into Ayesha, gasping as I do so."
        with vpunch
        "And she takes all that I have to give without hesitation."
        show hottub sex male ayesha ahegao with vpunch
        "Her entire body shaking as the very last of her energy is used up."
    hide hottub
    show hottub ayesha
    "Afterwards, Ayesha wraps her arms around me and presses herself against my side."
    "For all of her statuesque build and muscular body, the gesture feels gentle and tender in nature."
    "I take her in my arms as she lays her head on my shoulder and lets out a sigh of satisfaction."
    "There's no need for either of us to say a single word in that moment."
    "And so we simply enjoy the silence and the chance to relax together."
    $ hero.replace_activity()
    $ game.active_date.score += 20
    $ ayesha.sexperience += 1
    $ game.active_date.clothes = None
    return

label ayesha_fuck_date_male(location="hero"):
    $ game.play_music("music/roa_music/city_nights.ogg")
    scene bg bedroom1
    $ game.room = "bedroom1"


    if not ayesha.sexperience:
        call ayesha_fuck_date_first (0) from _call_ayesha_fuck_date_first
    else:
        call ayesha_fuck_date_intro_male (location) from _call_ayesha_fuck_date_intro_male


    call ayesha_dick_reactions from _call_ayesha_dick_reactions_2
    show ayesha naked
    $ FACIAL = False


    call ayesha_fuck_date_foreplay_male from _call_ayesha_fuck_date_foreplay_male


    show ayesha naked
    if 'ayesha_sub_event_02' in DONE:
        menu:
            "Continue her training":
                call ayesha_bdsm_choices from _call_ayesha_bdsm_choices_4
            "Not now":
                pass
    scene bg bedroom1
    show ayesha naked


    call ayesha_fuck_date_choices_male from _call_ayesha_fuck_date_choices_male



    call handle_npc_leaving (ayesha, _return) from _call_handle_npc_leaving_4
    if _return:
        return


    hide ayesha
    call ayesha_sleep_date_fuck (location) from _call_ayesha_sleep_date_fuck
    return

label ayesha_fuck_date_first(sexperience_min):
    $ game.play_music("music/roa_music/city_nights.ogg")
    show ayesha
    show ayesha at center, traveling (1.5, 1.0, (640, 1040))
    "When I first laid eyes on Ayesha, I couldn't get the image of her as some kind of raging Amazon out of my head."
    "And I don't mind admitting to the fact that I dreamed up some interesting scenarios that cast her in just that role."
    "But just as she turned out to be playing a role in the wrestling ring, that image proved not to be the real Ayesha at all."
    "In many ways, the gentle, smart and funny girl that I actually ended up getting to know was far more desirable."
    "And yet I did wonder if she might still prove to have that side to her once we took our relationship to another level."
    "But as we slip quietly through my bedroom door, Ayesha follows in my wake, almost as quietly as a mouse."
    "I can feel the strength of her grip as she holds onto my hand the whole time."
    "It's almost as if she's afraid to let go!"
    "The situation seems to strange and unexpected that I feel the sudden urge to laugh."
    "But then I realise just how insensitive that would be, and I instead I offer Ayesha a reassuring smile."
    mike.say "Hey, Ayesha."
    mike.say "Are you okay there?"
    show ayesha happy
    "Now it's Ayesha's turn to smile and offer a meek laugh in way of response."
    show ayesha curious
    "She shrugs, but then nods."
    "Which lets me know that she's nervous, but trying to keep it under control."
    show ayesha blush
    ayesha.say "I...I'll be fine, [hero.name] - really, I will."
    show ayesha at center, traveling (1.5, 0.3, (640, 1040))
    ayesha.say "So long as you're gentle with me..."
    "I can't tell you how strange it seems to hear those words coming from Ayesha."
    "She's literally one of the most imposing specimens of humanity I've ever laid eyes on."
    "And that's male and female alike!"
    "But then I guess I'm old enough to know that you should never judge a book by it's cover."
    "Or in this case, a girl by the fact that her arms are bigger than your legs!"
    mike.say "Don't worry, Ayesha."
    mike.say "We can go as slow and steady as you want."
    mike.say "I want to enjoy every moment of this, trust me."
    "Ayesha's expression doesn't change, but I feel her squeeze my hand tighter than ever."
    "Why does that make me feel a tingling, right inside of my chest?"
    "Am I actually turned on by the idea of being the one to take the lead with Ayesha?"
    "Am I excited at the mere thought of such an alpha female putting her trust in me?"
    show ayesha at center, traveling (2.0, 1.0, (640, 1340))
    "True to my word, I walk Ayesha over to the bed and guide her down to sit beside me."
    show ayesha naked with dissolve
    "And then we slowly set about the task of undressing each other."
    "It seems pretty crazy to feel this way, especially after all the times I've seen her in spandex before now."
    "But the experience of stripping off like this is enough to make my heart pound in my chest."
    "There's just something so open and vulnerable about Ayesha's big, brown eyes as she watches me."
    "It makes each inch of skin that's revealed feel like a revelation in miniature."
    "Maybe it's different to working out alongside her or watching her wrestle because she's not playing a role."
    "Here and now, we're not trying to play a character for the benefit of an audience."
    "We're just two people that are about to share all that they are with each other."
    "Once both of us are naked, I wait for a moment."
    call ayesha_dick_reactions from _call_ayesha_dick_reactions
    hide ayesha
    show ayesha kiss naked
    with fade
    $ ayesha.flags.kiss += 1
    "After a while I lean in to kiss Ayesha."
    "She responds almost instantly, wrapping her arms around my neck and pulling me in close."
    hide ayesha kiss
    show ayesha missionary nomc
    with fade
    "And there's no resistance as I gently push her down onto the bed."
    show ayesha missionary -nomc with dissolve
    "My cock, already hard thanks to my desire for Ayesha, brushes between her legs."
    "She sighs in anticipation, and the sensation of what lies down there makes me want her like never before..."
    menu:
        "Fuck her ass":
            $ ayesha.sub += 5
            "I know that I said I'd be gentle with Ayesha."
            "But surely that's not the same as being gentle with any other girl?"
            "I'm telling myself this because the moment I see her legs spread apart, I know that I want to fuck her ass."
            "I don't know why, but it just calls out to me."
            "Maybe because I unconsciously see it as a way to conquer Ayesha, tame her even."
            "Either way, I don't intend to give her the chance to object..."
            show ayesha missionary anal
            "So I angle my cock for the target I have in mind, and push myself right into her."
            "The moment that she feels where it's going, Ayesha's eyes go wide."
            show ayesha missionary mouth_pleasure
            ayesha.say "Ah..."
            ayesha.say "[hero.name]..."
            show ayesha missionary mouth_smile
            "She wriggles a little beneath me, as if she thinks I just lost my bearings for a moment."
            show ayesha missionary mouth_pleasure
            ayesha.say "You're gonna stick it in my..."
            ayesha.say "A...Ah...oh, oh...fuck!"
            show ayesha missionary eyes_close mouth_smile
            "Any thoughts or reservations Ayesha might have had fade away as her words become mere moans of pleasure."
            "The muscles that try to resist me are every bit as strong as those I've seen her building in the gym."
            "But they yield soon enough, letting my cock push ever further into her body."
            "And as those same muscles melt, so does Ayesha."
            show ayesha missionary mouth_pleasure eyes_ahegao
            "I watch with fascination as her face shows this change."
            "With my cock as deep into her as it will go, she looks up at me in a state of complete submission."
            mike.say "You like that, huh?"
            show ayesha missionary eyes_close
            "Ayesha nods, almost desperately."
            mike.say "Would you like more?"
            show ayesha missionary eyes_open
            "Ayesha nods again."
            mike.say "I didn't hear that, Ayesha."
            show ayesha missionary mouth_ahegao
            ayesha.say "Please, [hero.name]."
            ayesha.say "Please fuck my ass..."
            "Even when I was discovering that there was a softer side to Ayesha, I could never have imagined anything like this."
            "The thought that she could be so submissive and allow herself to be dominated in such a manner didn't even cross my mind."
            "But the very sight of her like this is more than enough to make me feel a hunger for what I'm about to do."
            "Slowly, as if determined to savour every single second, I start to move inside of Ayesha."
            "And picking up speed with each movement, she writhes beneath me more with each of those seconds too."
            "Before long, Ayesha is moaning and crying in time with my thrusts into her."
            "I can feel her muscles quivering around the shaft of my cock, squeezing and then relaxing over and again."
            "And I know that I can't keep this up for too much longer before I lose it..."
            call cum_reaction (ayesha, "anal", sexperience_min) from _call_cum_reaction_41
            if _return == "anal_inside":
                "All the time, I feel Ayesha's ass grabbing at me like a fist."
                "And truth be told, it feels much too good to stop that feeling now."
                "So I keep right on pounding away, pushing as deep into her as I can manage."
                "Ayesha takes everything that I have to give, her eyes almost begging for more."
                show ayesha missionary cum eyes_ahegao with hpunch
                "And then I feel myself pushing harder and further than before, spurred on as I cum."
                $ ayesha.love += 2
                $ ayesha.sub += 3
                with hpunch
                "Ayesha's eyes roll back into her head, and she goes perfectly silent as I fill her."
                with hpunch
                "The only sound to be heard in that moment is the both of us as we pant and gasp for breath."
            elif _return == "anal_outside":
                "I'm loving the sensation of Ayesha's ass as it grabs my cock like a clenched fist."
                "But I want to do something more than just shoot my load up her like this."
                "And so I use the last of my strength to pull out of Ayesha, just before I cum."
                show ayesha missionary out masturbate
                "The look of surprise on her face at the sudden sensation is quite something to see."
                show ayesha missionary eyes_open mouth_ahegao
                pause 0.2
                show ayesha missionary forth
                pause 0.2
                show ayesha missionary back
                pause 0.2
                show ayesha missionary forth
                pause 0.2
                show ayesha missionary back cum with hpunch
                "But it's added to a moment later as I cum over her shocked features."
                show ayesha missionary forth -cum
                pause 0.2
                show ayesha missionary back cum with hpunch
                pause 0.2
                show ayesha missionary forth -cum
                pause 0.2
                show ayesha missionary back cum with hpunch
                $ ayesha.sub += 5
                "The white streamers leave sticky stripes over Ayesha's open mouth and over her chin."
                with hpunch
                "And the rest spatters down over her breasts, still heaving as she struggles to catch her breath."
            $ ayesha.flags.anal = 1
        "Fuck her pussy":
            "I'm already aware of just how nervous Ayesha seems to be right now."
            "And I guess I should take things slow and keep them simple because of that."
            "But then it's not exactly like the notion of doing her in a vanilla fashion is unappealing!"
            "So I let the head of my cock brush between her legs one more time."
            "Just to let Ayesha know my intentions for what lies ahead."
            call check_condom_usage (ayesha) from _call_check_condom_usage_18
            if _return == False:
                return "leave_without_gain"
            if CONDOM:
                show ayesha missionary condom
            "For all of her hesitation and need to be lead, Ayesha catches me off guard the moment things really get started."
            "Because as soon as the tip of my cock begins to explore her lips, I find that they're already slick in anticipation."
            "I look Ayesha in the eye, seeing her smile and shrug at my obvious surprise."
            ayesha.say "I'm nervous, [hero.name]."
            ayesha.say "But this isn't my first time!"
            show ayesha missionary vaginal mouth_pleasure
            "It's almost the same second Ayesha says this that I realise my cock never stopped moving."
            "Which means that I feel it pushing between the lips of her pussy and then inside while my mind is elsewhere."
            "As a result, the sensation is that much more intense and tears my thoughts away from everything else."
            "Ayesha reacts in much the same way, her words melting away into moans of pure pleasure as I enter her."
            show ayesha missionary eyes_close
            "I see her eyes close and her smile turn into a panting expression of what she's feeling."
            "Maybe it's better this way, with me slipping inside of her without knowing the exact moment it happened."
            "Now all we have to worry about is the enjoyment that we're getting out of the experience right here and now."
            "I know that I certainly don't need any encouragement to keep this up."
            "And so I soon begin to quicken my pace, revelling in the moment."
            "Ayesha's body is as strong and solid as ever, but she feels warm inside, almost liquid around my cock."
            "The look of pleasure on her face is such that I'm not content merely to keep on watching it."
            "Instead I lean in close and slip my tongue into Ayesha's open mouth."
            "She shows no sign of resistance, returning the gesture as soon as she's able."
            "Locked together in this manner, I begin to caress her body."
            "My hands massage her thighs, buttocks and then her breasts."
            "And when I squeeze these last parts of her between my fingers, I feel her back arch in response."
            "It's all that I can do to keep on top of Ayesha from that moment on."
            "She bucks and squirms beneath me, working my cock so that I'm pushed to my uppermost limits."
            "And soon enough, I can feel myself on the verge of cumming..."
            call cum_reaction (ayesha, "vaginal", sexperience_min) from _call_cum_reaction_42
            if _return == "vaginal_condom":
                "In the moments that follow, I'm grateful beyond reason for having used protection."
                "It means that I can ride out the very last few seconds of the experience without having to worry."
                with hpunch
                "And so I enjoy the sensations that come with it, staying inside of Ayesha until the very last."
                with hpunch
                "She clings to me the whole time, as if unwilling to let it end."
                with hpunch
                "But when it inevitably does, we're wrapped up so tightly that all we notice is the feeling of holding each other."
            elif _return == "vaginal_outside":
                "I want to stay inside of Ayesha more than anything right now."
                "But I'm not about to ruin something this special for such a selfish reason."
                $ ayesha.sub += 1
                show ayesha missionary out
                "And so I pull out before the actual moment that I cum."
                show ayesha missionary eyes_ahegao
                "Ayesha's eyes go wide as she feels my cock slip straight out of her."
                show ayesha missionary eyes_open mouth_ahegao
                pause 0.2
                show ayesha missionary forth
                pause 0.2
                show ayesha missionary back
                pause 0.2
                show ayesha missionary forth
                pause 0.2
                show ayesha missionary back cum with hpunch
                "But she has no time to react before I cum over her shocked face."
                show ayesha missionary forth -cum
                pause 0.2
                show ayesha missionary back cum with hpunch
                pause 0.2
                show ayesha missionary forth -cum
                pause 0.2
                show ayesha missionary back cum with hpunch
                "The white streamers leave sticky stripes over Ayesha's open mouth, dribbling down her chin."
                "What's left spatters over her breasts, running down until it drips from her stiff nipples."
            elif _return == "vaginal_inside_pill":
                show ayesha missionary mouth_ahegao
                ayesha.say "Don't...stop...[hero.name]!"
                ayesha.say "I'm on the...pill!"
                $ ayesha.love += 1
                show ayesha missionary cum with hpunch
                "It's lucky that Ayesha stopped me to say just that, as I cum the seconds after she does so."
                with hpunch
                "This means that the sensation of losing myself inside of her is totally unexpected."
                with hpunch
                "She clings to me the whole time, as if unwilling to let it end as we're both swept away."
                show ayesha missionary eyes_close
                "And when the end comes, we're wrapped so tightly together that it feels impossible to let go."
            elif _return == "vaginal_inside_pregnant":
                show ayesha missionary mouth_ahegao
                ayesha.say "I'm pregnant...remember!"
                ayesha.say "So you can cum in me all you want..."
                "I feel the smile that spreads across my face at Ayesha's words, mirroring her own."
                "It's a small perk that comes with the miracle of creating a new life with her."
                $ ayesha.love += 1
                show ayesha missionary cum with hpunch
                "And so I keep right on going, filling Ayesha as I cum."
                with hpunch
                "She seems to love every moment of it too, clinging to me as if for dear life the whole time."
                show ayesha missionary eyes_close with hpunch
                "Afterwards, she collapses, finally satisfied as the semen is already beginning to seep back out of her."
            elif _return == "vaginal_inside_happy":
                "It's now or never - I have to pull out of Ayesha before it's too late."
                "But the very moment that I make a move to do so, I feel her legs wrap around me."
                mike.say "Ayesha..."
                mike.say "What are you..."
                show ayesha missionary cum with hpunch
                $ ayesha.impregnate()
                "Before I've even begun to struggle, I feel myself lose it inside of her."
                $ ayesha.love += 2
                show ayesha missionary eyes_ahegao mouth_ahegao with hpunch
                "Ayesha cries out at the same moment, but with delight, rather than alarm."
                "And all that I can think in the dying seconds is that she did this on purpose."
                "But for what reason, I have absolutely no idea!"
            elif _return == "vaginal_inside_mad":
                "Normally I'm totally on the ball when it comes to the business of cumming."
                "But I've spent so much time concentrating on making Ayesha comfortable, that my thoughts are elsewhere."
                $ ayesha.sub += 5
                show ayesha missionary cum with hpunch
                $ ayesha.impregnate()
                "This means that when I finally do cum, I'm still as deep inside of her as I can get."
                show ayesha missionary eyes_ahegao mouth_ahegao with hpunch
                ayesha.say "Ah...ah..."
                with hpunch
                ayesha.say "That feels am..."
                $ ayesha.love -= 20
                show ayesha missionary eyes_open mouth_pleasure
                ayesha.say "Oh god - the condom!"
                "In that moment, our eyes lock and the gravity of what just happened hits home."
                "And for the longest time, we just lie there, locked together without a clue what to do next..."
    return

label ayesha_fuck_date_intro_male(location="hero"):
    $ game.play_music("music/roa_music/city_nights.ogg")
    scene bg bedroom1
    show ayesha date normal
    if ayesha.sexperience % 7 == 0:
        "Ayesha looks eager as she hurries through the door to my bedroom, pulling me after her with some considerable strength."
        "The truth of the matter is that she could have easily made me follow her with even the least amount of effort."
        "But there's a definite thrill to being dragged towards the bed by a woman of her epic stature."
        "And so I put on a token show of defiance, enjoying the feeling of her tugging me back into line."
        "I guess this is what I was always hoping for, all those times that I was secretly dreaming of Ayesha."
        "The experience of being taken in hand and made to give the stunning Amazon exactly what she wants!"
        "Sure, I know that in reality there's far more depth to her personality than that."
        "And yet I still love to be taken in hand and to feel the strength of her limbs wrapped around me."
        "Ayesha shows the same kind of determination right now, as she begins to yank at my clothes."
        "I join in the effort, doing all that I can to undress myself."
        show ayesha topless with dissolve
        "But the whole time, I'm also trying to do the same to Ayesha."
        "The end result is that we both collapse on the bed, halfway between dressed and naked."
    elif ayesha.sexperience % 7 == 1:
        "I'm pretty sure that Ayesha could be more subtle if she tried, but I guess that she's just not in that kind of mood tonight."
        "Instead, I find myself being led into my bedroom as she grips my hand in her own."
        "At the same time, she has the other one placed firmly over the crotch of my pants."
        "The whole night Ayesha's been giving me obvious hints that she's interested in getting her hands on what's inside."
        "Not that the sheer amount of stroking, squeezing and eyeing of my cock has done anything but make me want it too!"
        "And so I begin trying to strip off using my free hand almost the same moment that the door closes behind us."
        "Ayesha seems to notice the fact that this slows me down a little, and glances back over her shoulder to see what's up."
        show ayesha happy
        "But the moment that she sees my frantic efforts, a smile spreads across her face and she turns to begin pulling me even harder."
        show ayesha joke
        ayesha.say "You'd better hurry up and get that thing out, [hero.name]."
        ayesha.say "Or else I might just have to tear off your pants to get at it!"
        "I begin to nod eagerly at this, almost falling over as I try to do as I'm told."
        "Though I'm sure Ayesha's just joking, there's always the suspicion that she might be as good as her word!"
        show ayesha topless with dissolve
        "Now that she's standing by the bed, Ayesha starts to take off her own clothes too."
        "And I can see instantly from the look on her face that she knows how much of a distraction that is."
        show ayesha naked blush with dissolve
        "My attention is agonisingly divided between pulling off the last thread of clothing and watching Ayesha do the same."
        "I know that she's enjoying every single moment as much as it's torturing me, I can see it in her eyes."
        "But the moment that I'm finally naked, something seems to change in her expression."
    elif ayesha.sexperience % 7 == 2:
        "Ayesha might have been a little shy when things first started to get intimate between us."
        "Almost needing to be taken in hand and shown that she could trust me before things could really get going."
        "But now that I've managed to earn that same measure of trust from Ayesha, it feels like we're making up for lost time."
        "And nothing could be a better illustration of that than the way she's leading me into my bedroom right now."
        "There's no hesitation in her manner, the confidence that she feels shining through in all that she does."
        "But at the same time, Ayesha doesn't yank me towards the bed either, instead taking her sweet time about it."
        "The whole thing makes it feel like she's so much more in control than she ever was before now."
        "Like she knows what she wants and is sure that she can use her sensual wiles to get it."
        show ayesha topless with dissolve
        "And she begins her efforts at seduction by slowly stripping off in front of me as I sit on the bed."
        "Before now, the very notion of Ayesha making a show of getting naked would have seemed almost impossible to imagine."
        "But here she is, teasing off each item of clothing that she's wearing."
        "Tossing them aside as my eyes eagerly take in every inch of flesh that's revealed below."
        "In contrast, I struggle to take off a single thing without a serious amount of struggle and effort."
        "Mainly this is because I can't tear my eyes away from Ayesha for long enough to concentrate for more than a second."
        "But it's not just me that's getting off on the little strip-show that's happening before me."
        "For all that she's got me hypnotised with what she's doing, I can see that Ayesha's seriously turned-on too!"
        "Maybe she's finally starting to channel some of the swagger and self-confidence that she seems to show elsewhere?"
        "The same confidence that makes her smile as she's admired in the gym."
        "Or the confidence that allows her to sneer and snarl in the wrestling ring."
        "Either way, I know that she's enjoying having my eyes on her while she performs."
        show ayesha naked with dissolve
        "And now that she's totally naked, she climbs onto the other side of the bed stretching as she does so."
    elif ayesha.sexperience % 7 == 3:
        "Almost from the moment that the door to my bedroom closes behind us, I know that Ayesha's in a mood to take things slow."
        show ayesha a
        "It shows in that way that she walks across the room, looking back at me over her shoulder as she goes."
        show ayesha b
        "And it's obvious in the languid way that she stretches the muscles of her body once she reaches her destination too."
        show ayesha a
        "Not that any of this is a disappointment from where I'm standing."
        show ayesha b
        "I sometimes think that I could just watch Ayesha working the kinks out of her muscles for hours on end."
        show ayesha a
        "Like right now, the look on her face as she rubs the muscles of her neck is such a turn-on!"
        show ayesha sad
        ayesha.say "Mmm..."
        ayesha.say "My body feels so tense since my last match."
        ayesha.say "It's like I'm made out of knots or something!"
        "Her huge, brown eyes meet mine, and I know instantly that she's not just complaining about the pain she's in."
        show ayesha blush
        "Ayesha's giving me a not-so-subtle hint at just what she wants me to do to her tonight."
        "I shrug, trying not to look too obvious as I play along with the little act she's putting on."
        mike.say "Well, I could always take a look at that for you."
        mike.say "I took a massage course once, you know?"
        show ayesha happy
        ayesha.say "Really?"
        mike.say "Ah, no...not really."
        mike.say "But how hard can it be?"
        show ayesha joke at startle
        "Ayesha chuckles at this and shakes her head."
        ayesha.say "Okay, [hero.name], you're up."
        ayesha.say "But just don't pinch a nerve, yeah?"
        "I nod eagerly as Ayesha sits down on the bed, shouldering out of her top."
        "She looks back over her shoulder as I put my hands upon her, already smiling in anticipation."
        show ayesha happy
        ayesha.say "Mmm..."
        ayesha.say "I feel better already!"
        "I begin to rub Ayesha's shoulders, gently feeling the lines of her muscular neck."
        "And while I'm sure she was using it as a come-on line, she's actually pretty knotted up for real too."
        "Aware that I could be doing more harm than good, I keep things safe as I rub her tangled sinews."
        "But for all that I'm an amateur at this, Ayesha still seems to be enjoying my attentions."
        "She lets out pleasant and very arousing moans of pleasure whenever I apply even the smallest amount of pressure."
        "And the irony is that the softer she gets, the harder I become in response."
        show ayesha joke
        ayesha.say "Oh, [hero.name] - you've got magic hands!"
        ayesha.say "Maybe you should keep right on going?"
        show ayesha topless with dissolve
        "As if to underline the question, Ayesha pulls down the straps of her bra and unhooks it around the back."
        "I don't need to be told twice, and my hands are soon travelling further down her back."
        show ayesha naked with dissolve
        "Ayesha keeps right on going, stripping off more and more of her clothes as I work my way lower."
        "At the same time, I strip off my own clothes and climb onto the bed behind her."
        "She yelps in amusement at the sensation of my cock rubbing and bouncing against her buttocks."
        ayesha.say "Hello, little guy!"
        "I'm about to object to the implications of what Ayesha just said."
        "But then she stops me in my tracks with her next line."
        ayesha.say "I think I could use some attention down there."
        ayesha.say "You know - the muscles that only YOU can reach?"
    elif ayesha.sexperience % 7 == 4:
        "Of all the things I love about Ayesha, her shyness always comes near the top of the list."
        "I know how crazy that must sound, what with her looking like a literal Amazon."
        "But outside of the wrestling ring, she's a different girl entirely."
        "She's pretty self-conscious when it comes to her size and build."
        "So it takes a lot of coaxing to get her to come out of her shell."
        "When we're out on a date, I have to be gentle and understanding with her."
        "But it's always worth the effort, because it brings out the real Ayesha."
        "And that girl's sensitive, funny and most of all, deeply passionate."
        "Though the passion tends to come out later, usually when we're alone!"
        "And tonight I must have done well in my efforts to bring it out of her."
        "Because the moment I close the door behind me, Ayesha pounces!"
        show ayesha joke
        ayesha.say "Come here, [hero.name]!"
        ayesha.say "Right now!"
        "I feel Ayesha's arms wrap around me like a couple of pythons."
        "She pulls me into her embrace, pinning my body against her own."
        "I can feel the muscles moving under her skin, like coiled steel."
        hide ayesha
        show ayesha kiss
        with fade
        $ ayesha.flags.kiss += 1
        "But when she puts her lips to mine, it's a different story entirely."
        "Ayesha kisses me with a delicate passion that's hard to describe."
        "It's tentative at first, despite the hunger in the way she's holding me."
        "And it doesn't become any more intense until I return the kiss."
        "Only then does Ayesha begin to push her tongue between my lips."
        "From there we seem to be locked in a spiral of ever increasing intensity."
        "Each of us is trying our best to pull off the other's clothes."
        "But at the same time we're also trying to cross the room and reach the bed."
        "In the wrestling ring, Ayesha always seems to be the picture of coordination."
        "But right now she's as clumsy and confused as I am."
        "Neither of us wants to break the kiss or pull away from our embrace."
        "Yet we desperately want to get naked and make it to the bed."
        "Finally I feel the last of my clothes being torn away."
        show ayesha kiss naked with dissolve
        $ ayesha.flags.kiss += 1
        "And a moment later I manage to return the favour for Ayesha."
        "Then I feel the back of my legs bump into the bed."
        "Ayesha seems to realise what this means a moment before I do."
        "Because she hoists me off my feet and into the air."
        hide ayesha kiss
        show ayesha naked
        with vpunch
        "Then she literally slams me down onto the mattress."
        "I find myself looking up at her towering over me."
        "And suddenly I know what it must feel like to be her opponent in the ring!"
        "Before I can even think of moving, Ayesha leaps into the air."
        "I feel like I'm watching her in slow-motion."
        "Her body hovers over me in that moment, and I can see every inch of it."
        "But then time speeds up again, my perception of it returning to normal."
        "And Ayesha lands atop me, the bed straining under the sudden increase in weight."
        mike.say "Okay, okay!"
        mike.say "You got me, Ayesha!"
        mike.say "I quit, you win!"
        show ayesha happy at startle
        "Ayesha laughs out loud at my playing along with her."
        "She has a sparkle in her eyes, a curl to her mouth as she smiles."
        "I can see just how excited she is right now, how turned-on."
        "And I can't help being aroused in turn by the thought of being at her mercy."
        "My cock was already hard the moment she pounced on me."
        "But now it's starting to get painful as I wait to see what she has in mind."
        show ayesha joke
        ayesha.say "If I win, then I get to take what I want!"
        ayesha.say "I get to do with you as I please!"
        ayesha.say "And I want this!"
        "I gasp as I feel Ayesha reach down and grab my cock."
        "She squeezes it hard as she looks me straight in the eye."
        "I can't help nodding eagerly as she does this."
        "I want her to have it, almost as much as she wants it herself!"
        mike.say "Anything you want, Ayesha!"
        mike.say "Just take it - please!"
        show ayesha happy at startle
        "Ayesha laughs again as she straddles me, pinning me to the bed."
    elif ayesha.sexperience % 7 == 5:
        "Almost from the moment that the door to my bedroom closes behind us, I know that Ayesha's in a mood to take things slow."
        "It shows in that way that she walks across the room, looking back at me over her shoulder as she goes."
        "And it's obvious in the languid way that she stretches the muscles of her body once she reaches her destination too."
        "Not that any of this is a disappointment from where I'm standing."
        "I sometimes think that I could just watch Ayesha working the kinks out of her muscles for hours on end."
        "Like right now, the look on her face as she rubs the muscles of her neck is such a turn-on!"
        ayesha.say "Mmm..."
        ayesha.say "My body feels so tense since my last match."
        show ayesha blush
        ayesha.say "It's like I'm made out of knots or something!"
        "Her huge, brown eyes meet mine, and I know instantly that she's not just complaining about the pain she's in."
        "Ayesha's giving me a not-so-subtle hint at just what she wants me to do to her tonight."
        "I shrug, trying not to look too obvious as I play along with the little act she's putting on."
        mike.say "Well, I could always take a look at that for you."
        mike.say "I took a massage course once, you know?"
        show ayesha normal
        ayesha.say "Really?"
        mike.say "Ah, no...not really."
        mike.say "But how hard can it be?"
        "Ayesha chuckles at this and shakes her head."
        ayesha.say "Okay, [hero.name], you're up."
        show ayesha happy
        ayesha.say "But just don't pinch a nerve, yeah?"
        "I nod eagerly as Ayesha sits down on the bed, shouldering out of her top."
        "She looks back over her shoulder as I put my hands upon her, already smiling in anticipation."
        ayesha.say "Mmmh..."
        show ayesha normal
        ayesha.say "I feel better already!"
        "I begin to rub Ayesha's shoulders, gently feeling the lines of her muscular neck."
        "And while I'm sure she was using it as a come-on line, she's actually pretty knotted up for real too."
        "Aware that I could be doing more harm than good, I keep things safe as I rub her tangled sinews."
        "But for all that I'm an amateur at this, Ayesha still seems to be enjoying my attentions."
        "She lets out pleasant and very arousing moans of pleasure whenever I apply even the smallest amount of pressure."
        "And the irony is that the softer she gets, the harder I become in response."
        ayesha.say "Oh, [hero.name] - you've got magic hands!"
        show ayesha happy
        ayesha.say "Maybe you should keep right on going?"
        show ayesha topless with dissolve
        "As if to underline the question, Ayesha pulls down the straps of her bra and unhooks it around the back."
        "I don't need to be told twice, and my hands are soon travelling further down her back."
        "Ayesha keeps right on going, stripping off more and more of her clothes as I work my way lower."
        show ayesha naked blush with dissolve
        "At the same time, I strip off my own clothes and climb onto the bed behind her."
        "She yelps in amusement at the sensation of my cock rubbing and bouncing against her buttocks."
        show ayesha happy
        ayesha.say "Hello, little guy!"
        "I'm about to object to the implications of what Ayesha just said."
        "But then she stops me in my tracks with her next line."
        ayesha.say "I think I could use some attention down there."
        show ayesha blush
        ayesha.say "You know - the muscles that only YOU can reach?"
    elif ayesha.sexperience % 7 == 6:
        "I'm feeling pretty chill and relaxed as Ayesha and I make it back to my place."
        "The date we've just been on went really well, and we're both still buzzing from it."
        "And I think the fact that we had more than a couple of drinks is helping matters too."
        "I mean, we're not rolling into the house drunk or anything like that."
        "More like it's just taken the edge off of and lowered out inhibitions a little."
        "I say this because the moment I close my bedroom door behind us, Ayesha leaps into action."
        "I turn around to find her standing right behind me."
        hide ayesha
        show ayesha kiss
        with fade
        $ ayesha.flags.kiss += 1
        "And before I can say a word, she wraps her arms around me tightly."
        "By that I don't mean that she crushes me in a rib-cracking bear-hug."
        "Ayesha's embracing me, pressing her body against mine in a sensual manner."
        "It's just that when she does that kind of thing, the experience it pretty intense!"
        "Believe me, if you've never been hugged by an Amazon before, you should try it."
        "I didn't think it was possible to feel so safe and so aroused at the same time!"
        "Ayesha kisses me too, her tongue sliding into my mouth."
        "All the while my hands are all over her body."
        "The feel of her feminine yet muscled form already getting me hard."
        hide ayesha kiss
        show ayesha
        with fade
        "That fact isn't lost on Ayesha either."
    else:
        "I've been waiting all night for the chance to get Ayesha alone, and those few hours felt like forever."
        hide ayesha
        show ayesha kiss
        with fade
        $ ayesha.flags.kiss += 1
        "And so the very moment that the bedroom door closes behind us, I take her head in my hands and kiss her hungrily."
        "I feel her jump a little at the way sudden surprise of my actions, taking her off-guard and unprepared."
        "But there are two things that show me Ayesha's into what I'm doing."
        "Neither of which requires as much as a single spoken word on her part."
        "The first is that she's perfectly capable of stopping me if she wanted to."
        "Hell, I'm pretty sure she could tie me up like a goddamn pretzel if the urge took her!"
        "And the second is far more simple, immediate and instinctive."
        "It's the fact that it only takes a couple of seconds for Ayesha to surrender completely to the kiss."
        "In fact, she seems to go further than that, offering no resistance as I run my hands down her back."
        "She returns the embrace, letting herself be pulled close to me."
        "But I can sense from her body-language that Ayesha is happy to let me take the lead."
        "And that's not an opportunity that I'm about to let pass me by!"
        "Still kissing her, I walk Ayesha slowly backwards."
        "She comes without protest, only stopping when back of her legs hit the bed."
        hide ayesha kiss
        show ayesha
        with fade
        "Taking this as my cue, I break the kiss, hearing her sigh as I do so."
        "Staying as close to Ayesha as possible, I begin to strip off her clothes as quickly as I can."
        "I don't go so fast or clumsily as to fumble the task."
        "But my haste is more than enough to let her know just how much I want to see her naked body."
        "All the same, Ayesha makes no effort to help me or make the task any easier."
        "And I get the distinct feeling that she's actually enjoying the way I've taken control of the situation too."
        "Of course this serves to turn me on all the more."
        "The idea of this stunning, powerful Amazon of a woman totally surrendering herself to me."
        "Tell me what kind of guy wouldn't get a serious kick out of that?"
        "By now I have Ayesha stripped almost to the waist, her breasts freed from her bra."
        "And for a moment, I pause in the act of stripping her to lean in and rest my head against them."
        "With one nipple between my lips and the other pinched in my fingers, I spend some time giving them attention."
        "I hear Ayesha moan in appreciation of my efforts, her chest rising and falling as her heart beats ever faster."
        ayesha.say "Ah..."
        ayesha.say "Ah...[hero.name]!"
        "And then I feel her cradle my head in her hand, pulling me even closer to her chest."
        "The other begins to fumble at the clothes that remain below her waist, hastily trying to be rid of them."
        "So still with her nipple in my mouth, I reach down and help her to get the job done."
        show ayesha naked with dissolve
        "Soon our combined efforts are enough to see Ayesha completely naked."
        "Slowly and gently, I let go of her nipple and stand up in front of her."
        "She watches me intently as I make a quick job of removing my own clothes too."
        "I step so close to her that our bodies are pressed against each other."
    return

label ayesha_fuck_date_foreplay_male:
    if ayesha.sub >= 25 or hero.sexperience >= 20:
        menu:
            "Ask Ayesha for a blowjob" if ayesha.sub >= 25:
                call ayesha_fuck_date_blowjob from _call_ayesha_fuck_date_blowjob
                if not hero.fitness >= 75 and not hero.sexperience >= 20:
                    $ ayesha.love -= 2
                    return
            "Give Ayesha oral" if hero.sexperience >= 20:
                call ayesha_fuck_date_cunnilingus from _call_ayesha_fuck_date_cunnilingus


    call stop_all_sfx from _call_stop_all_sfx_8
    return

label ayesha_fuck_date_blowjob:
    if game.week_day % 2 == 0:
        "Ayesha's eyes are drawn straight to my cock, and I can see that she's only got one thing on her mind."
        "All of this excitement means that it was already stirring into life before now."
        "But the sight of Ayesha's naked body and the knowledge of what she wants to do to me..."
        "Well, let's just say that the combination of the two is more than enough to finish the job!"
        ayesha.say "Now that's what I'm talking about."
        ayesha.say "Mmm...I can already feel it between my lips!"
        mike.say "I...uh...okay, Ayesha."
        mike.say "Just...just be gentle with me...okay?"
        "Ayesha chuckles at this, in what can only be described as a wicked way."
        ayesha.say "Oh, [hero.name], that's so cute!"
        ayesha.say "And I might have done it too."
        ayesha.say "That is, until I saw how sweet you are when you're frightened..."
        "And with that, Ayesha shoves the palm of her hand hard against my chest."
        "The blow isn't hard enough to really hurt."
        "But it's more than sufficient to send me toppling over backwards."
        "I land gasping on the bed, disoriented from being pushed over without warning."
        "And my sense of confusion only becomes worse as Ayesha literally pounces on me from above!"
        "By this point, she's not talking to me anymore."
        hide ayesha
        show ayesha handjob
        with fade
        "Instead Ayesha makes what can only be described as purrs and growls."
        "And this coupled with the fact that she seems to be stalking me like a predator makes the hair on the back of my neck stand up!"
        "Leaning over my groin, Ayesha opens her mouth and slowly licks her lips."
        "Her head is no more than an inch from the head of my cock as it stands to attention."
        "She catches my eye as she sinks down further still, the shaft starting to obscure her features."
        show mouth_insert ayesha zorder 1 at zoomAt(1, (820, 40))
        show ayesha blowjob suck
        with fade
        "And then I feel her lips as they begin to kiss, her tongue as it begins to lick."
        "Ayesha takes her time, exploring every inch of my cock as she works her way back up again."
        "The feeling of her progress is thrilling and more than a little scary."
        "This is because as well as using her lips and tongue, she's not afraid to use her teeth too."
        "Here and there, the kisses and licks are broken by a nip or bite that makes me twitch with pain."
        "But the feeling is never too long or delivered with anything that could be mistaken for malice."
        "Instead the sudden twinges add to the sensual experience, making the pleasure all the more acute and intense."
        "This means that by the time Ayesha has finally reached the tip of my cock, I'm already panting and breathless."
        "By now her eyes are level with mine once more, and I see that the look in them has changed."
        "Rather than the fierce hunger I saw there before, Ayesha now regards me with an almost demure gaze."
        "Perhaps she satiated the former feeling as her lips climbed the shaft."
        "Or perhaps she's just lulling me into a false sense of security..."
        "But whatever the real reason, she holds my eye as she slides the head of my cock between her lips."
        "I hold my breath as I feel the softness of them, and then the sudden contrast of her teeth beyond."
        "Before I can worry too much about what Ayesha might choose to do next, I'm distracted by her tongue."
        show ayesha blowjob deepthroat
        "It wraps around the head and then the shaft as the whole thing goes deeper into her mouth."
        "And it feels like nothing that I have the power to describe!"
        "For a moment I let my head fall backwards and onto the bed, surrendering myself to the experience."
        "Right now, Ayesha could choose to do whatever she wants to me, and I wouldn't as much as flinch."
        "That's just how good what she's already doing to me feels."
        "It feels like an age before I can gather the will to raise my head again."
        show ayesha blowjob suck closed
        "But in truth, it can't be more than a minute or so that's passed."
        "The first thing I see is that Ayesha has almost three quarters of my cock inside of her mouth."
        "Her head is bobbing up and down rapidly as she works away at it with enthusiasm."
        "I can hear the sound of her sucking and licking all the while that I can feel it."
        "Ayesha's cheeks are turning red with the effort involved, her eyes closed in concentration."
        show ayesha blowjob deepthroat opened
        "So when they suddenly open and fix on mine again, I almost jump in surprise."
        show ayesha blowjob suck
        "The look of intimacy and surrender in her gaze is such a contrast with the way that she pounced on me."
        "And as unbelievable as it sounds, this is what makes my heart begin to flutter in my chest."
        "Not to mention what pushes me over the edge and makes me cum too!"
        menu:
            "Cum on her face":
                show ayesha blowjob out
                "Ayesha blinks and begins to gag as I make an effort to pull my cock out of her mouth."
                "The move takes her by complete surprise, almost breaking the spell of the previous moment."
                "Sure, I regret doing that to her, but I'm already committed to ending this a different way."
                "I hear the sound of her coughing as the head pops out from between her lips."



                show ayesha blowjob cum closed with vpunch
                "And then, unable to hold on for a second longer, I shoot my load straight into her face."
                with vpunch
                "As fate would have it, Ayesha has just opened her mouth to ask me what's going on."
                show mouth_insert ayesha cum
                show ayesha blowjob facecum opened -cum
                with vpunch
                "Which means that, as my cock pumps all that it has at her, more than half hits her right there."
                "Her lips close, but she's already swallowed enough that I can see and hear it go down her throat."
                "The rest reaches higher, spattering around her eyes and forehead."
                "And then, as gravity takes hold, it runs down over her eyes, nose and cheeks."
                $ ayesha.sub += 2
                $ FACIAL = True
            "Cum in her mouth":
                "I couldn't pull my cock out of Ayesha's mouth now, even if that was what I wanted."
                "And so instead I keep still as she seems to be staring straight into my soul."
                show ayesha blowjob closed
                "She must know what's about to happen, and so I can only assume that she wants it too."
                show mouth_insert ayesha cum
                show ayesha blowjob deepthroat cum
                with vpunch
                "And sure enough, as soon as I feel myself cumming, she keeps right on going."
                with vpunch
                "Ayesha gags and coughs as I shoot my load inside of her mouth."
                with vpunch
                "But she shows no sign of it being too much for her to handle."
                "Some of it she manages to swallow without choking while she does so."
                show ayesha blowjob suck
                "And perhaps half of what she took in her mouth begins to seep out a moment later."
                "It oozes from between Ayesha's lips, running back down the few inches of my cock not inside of her mouth."
                "Her cheeks are burning red by now, and yet her eyes are filled with an intense look that's harder to read."
                "Some of it's submission and a large part of it must be the fatigue that she's feeling right now."
                "But I'm also sure that there's a good deal of affection in there as well."
                "And I know this because I'm feeling the same way too..."
                $ ayesha.sub += 2
        hide mouth_insert
        hide ayesha blowjob
    else:
        "Ayesha gives me a knowing smile as she begins to climb onto the foot of the bed."
        "Laid flat on my back, I try to keep as still as I possibly can, just watching her progress."
        "The only part of me that moves at all is my cock, which can't help beginning to swell."
        "Just the sight of Ayesha getting closer is more than enough to ensure that I quickly become hard."
        "And by the time she crawls between my legs, it waves before her face, almost obscuring my view of her."
        hide ayesha
        "Resting her hands on my thighs, Ayesha leans her head forwards and down, meaning I cans see even less of her than before."
        show ayesha handjob with fade
        "I raise my own head, trying in vain to see what she's getting up to."
        "But then I gasp in surprise, as I feel her begin to lick around the base of my cock."
        "Ayesha moves at an almost agonisingly slow pace, working her way towards my balls."
        "And once she's there, she takes them into her mouth, one after the other."
        "The sucking that follows is pretty hard to describe or put into words."
        "Suffice to say that the sensation of Ayesha sucking away on them is enough to make me grab handfuls of the bedclothes."
        "One moment I think that the pain is going to become too much, and then the next I think she's going to make me cum."
        "I don't know if my response makes Ayesha think that I'm enjoying myself too much."
        "Or else maybe she senses that I might peak too soon and deny her that much more fun."
        "Either way, she releases my balls a moment later."
        "But before I can feel in the slightest bit dejected, I feel her lips on the shaft of my cock."
        hide ayesha
        show mouth_insert ayesha zorder 1 at zoomAt(1, (820, 40))
        show ayesha blowjob suck
        with fade
        "Ayesha proceeds to lick and kiss her way from the bottom to the very top."
        "Her progress as slow as before, as if she's savouring every moment on the way up."
        "And apart from the sensation, I don't know which is more of a turn on."
        "The sight of her slick lips as I catch the occasional glimpse of them."
        "Or the sound of them as they slip around my skin and against her tongue."
        "Only when she finally reaches the head does Ayesha pause to look me in the eye."
        "As she does this, she rolls her tongue around the very tip and uses her lips to guide it into her mouth."
        "And now that she has me right where she wants me, Ayesha doesn't waste any time in getting on with the job."
        "Even before I can fully appreciate the feeling of my cock being inside of her mouth, she swallows more of it still."
        "There's no pause or hesitation on her part, and soon enough, fully half of the length is past her lips."
        show ayesha blowjob deepthroat
        "I watch, gasping for breath as Ayesha's full, plump lips move steadily downwards."
        "They glisten from the spit that's lubricating all the parts involved."
        "And just looking at them makes me want to feel myself pushing into the lips of her pussy too."
        "By now, Ayesha's mouth is all but down to my balls, her eyes closed as she concentrates on the task at hand."
        "Even though her head is only moving ever so slightly, the feeling is still quite incredible."
        show ayesha blowjob closed
        "Every time she bobs up and down, I feel like crying out at the way it touches me so deeply."
        "I have no idea how deep into her throat Ayesha has my cock at this stage."
        "But the sounds that are coming out of her mouth make me think that she can't be breathing easily."
        "Which makes the fact that I'm about to cum all the more welcome..."
        menu:
            "Cum in her mouth":
                "My hands shoot out, taking hold of Ayesha's head so that she can't hope to struggle free."
                show ayesha blowjob suck opened
                "Her eyes snap open at this, but she makes no attempt to break free from my grip."
                "Instead she holds my eye, looking straight at me without flinching once."
                show ayesha blowjob deepthroat closed with vpunch
                "And then I let myself go, my cock buried deep inside of her mouth."
                show mouth_insert ayesha cum
                with vpunch
                "Ayesha coughs and splutters as the cum hits the back of her throat."
                show ayesha blowjob cum with vpunch
                "But somehow she manages to keep from gagging, choking it down as she does so."
                "All the time she looks at me still, letting me know that she's allowing me to do this to her."
                "And then finally, when I'm utterly spent, I let her go."
                "Ayesha drags her mouth off of my cock then sucking in a lungful of air."
                show ayesha blowjob suck
                "And then she raggedly gasps for breath as a mixture of cum and drools from her lips."
            "Cum on her face":
                "My hands shoot out, taking hold of Ayesha's head and I pull her off of my cock."
                show ayesha blowjob out opened
                "Her eyes snap open at this, but she makes no attempt to break free from my grip."
                "Instead she holds my eye, looking straight at me without flinching once."
                "And then I let myself go, my cock still bobbing before her face."
                show ayesha blowjob cum closed with vpunch
                "The cum hits her right between the eyes, making her snap them shut."
                with vpunch
                "Ayesha gets painted pretty much from one side of her face to the other."
                show ayesha blowjob facecum opened -cum with vpunch
                "Streamers of sticky, white cum begin to run down her cheeks and the sides of her nose."
                "Ayesha opens her eyes and looks straight at me again, letting me know that she's allowing me to do this to her."
                "And then finally, when I'm utterly spent, I let her go."
                $ FACIAL = True
        $ ayesha.sub += 2
        "Ayesha hauls herself upwards until she's curled between my legs, her head resting on my stomach."
        "She stays there, perfectly still and so quiet that I can't be sure if she's even awake."
        "As satisfied as she seems to be, I make no effort to rouse her."
        "Instead I just lie there too, perfectly happy to enjoy the afterglow that she's given me."
    hide mouth_insert
    hide ayesha blowjob
    return

label ayesha_fuck_date_cunnilingus:





































































    "Ayesha's eyelashes flit against my cheek, her breath is warm against my ear."
    "But still she holds back from taking the lead, letting me wrap her tightly in my arms."
    "I hold her against me for perhaps half a minute, stroking her magnificent body with my hands."
    "And then I lay her down onto the bed, gently and slowly, following her as she reclines."
    "At first I simply lay atop Ayesha, enjoying the feeling of her body spread out beneath me."
    "I don't want to sound crazy, but it really is the kind of thing someone should paint in oils!"
    "I kiss her mouth for a moment, and then begin to travel downwards."
    "Ayesha throws her head back into the pillows as I kiss her neck and then pass over her breasts."
    "I take my time with her stomach, feeling the ridges of her firm muscles as they twitch beneath her skin."
    "And once I sink below her waist, I make a point of skirting around the soft, delicate lips of her pussy."
    "But before I can get to work on it, Ayesha twists herself beneath me."
    hide ayesha
    show ayesha cunnilingus eyes_semiclose mouth_smile
    with fade
    "She turns onto her belly and then clambers onto all fours."
    "This forces me to back off a little, enough to give her the room she needs to move."
    ayesha.say "Shit..."
    ayesha.say "[hero.name]..."
    ayesha.say "Don't tease me like that...please!"
    ayesha.say "If you're going to do that to me, then do it right."
    "I can't help but smile at the hint of near desperation in Ayesha's voice."
    "Maybe she sees my lips twist with amusement, maybe not."
    "Either way it makes me all the more determined to do a good job."
    hide ayesha
    show ayesha cunnilingus eyes_close mouth_normal mike
    with fade
    "And if she thinks it'll be better from this angle, then what the hell."
    "That thought makes the bitter, yet compelling taste of her pussy all the more delightful upon my tongue."
    "And when I finally relent and begin to work my way inside of her, I thrill as though licking a live battery."
    "For a brief moment, I look up and see that Ayesha's gazing back at me over her shoulder."
    "Her eyes are focussed on me and nothing else."
    "One of her hands is playing with her breasts, perhaps in an attempt to replicate the touch of my own."
    menu:
        "Continue":
            if hero.sexperience < 30 or ayesha.sub < 25:
                "I turn my eyes back down to the task at hand, devoting all of my attention to Ayesha's pussy."
                "My tongue works away tirelessly, almost starting to cramp before I'm halfway done."
                show ayesha cunnilingus mouth_ahegao eyes_ahegao squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                pause 0.2
                show ayesha cunnilingus squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                "And I hear Ayesha moan and cry out, showing her appreciation for my efforts."
                "She keep on like that until the very last, when I'm utterly spent and just can't go on."
                show ayesha cunnilingus eyes_close mouth_pleasure
                "Afterwards, she purrs like a satisfied cat, stroking herself as she does so."
                $ ayesha.love += 1
                $ ayesha.sub -= 1
                ayesha.say "Mmm..."
                ayesha.say "That was something else, [hero.name]!"
                "I nod and smile, pleased to have been able to pleasure her in such a way."
                "The taste of her pussy still lingering on my tongue."
            else:
                "I turn my eyes back down to the task at hand, devoting all of my attention to Ayesha's pussy."
                "My tongue works away tirelessly, and I ignore any hint of cramping or exhaustion."
                "I hear Ayesha begin to moan and cry at my efforts, which only serves to spur me on to do more."
                "And pretty soon her cries have transformed into actual screams of pure, unadulterated pleasure."
                show ayesha cunnilingus mouth_pleasure eyes_open
                ayesha.say "Ah...ah...ah..."
                ayesha.say "Oh fuck..."
                ayesha.say "[hero.name]..."
                ayesha.say "What are you doing to me?!?"
                ayesha.say "Whatever it is...don't stop!"
                $ ayesha.love += 1
                $ ayesha.sub += 1
                "My tongue caresses Ayesha's clit, circling it over and over again."
                "And it's then that she really loses her shit."
                "I feel her muscles tensing, and I press my face even closer against her pussy."
                "For a moment, I actually think I'm going to suffocate myself with her groin."
                "But then I feel her entire body begin to buck and twitch."
                "Which tells me that she's about to cum."
                show ayesha cunnilingus mouth_ahegao eyes_ahegao squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                pause 0.2
                show ayesha cunnilingus squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                "And so I ride the entire thing out with my face pressed into Ayesha's pussy."
                show ayesha cunnilingus eyes_close mouth_pleasure
                "Afterwards, she lays flat on her belly, utterly spent and unable to summon the will to speak."
                show ayesha cunnilingus eyes_semiclose mouth_smile
                "Instead she simply smiles at me, exhausted and laid wide open like never before."
                "Which tells me more than words ever could."
        "Lick her ass" if hero.sexperience >= 30:
            "Suddenly an idea occurs to me, one that I just can't explain."
            "But once it's in my head, I just can't seem to dislodge it."
            "This idea makes me raise my head a little."
            "Just enough to be on level with Ayesha's muscular buttocks."
            show ayesha cunnilingus anal
            "Then I lean forwards, pushing my tongue between them."
            show ayesha cunnilingus eyes_open mouth_pleasure
            ayesha.say "Ungh..."
            ayesha.say "What..."
            ayesha.say "What are you doing?!?"
            show ayesha cunnilingus eyes_semiclose mouth_normal
            "Ignoring Ayesha's question, I push ahead with my spontaneous plan."
            if hero.sexperience < 40 or ayesha.sub < 35:
                "I turn my eyes back down to the task at hand, devoting all of my attention to Ayesha's ass."
                "My tongue works away tirelessly, almost starting to cramp before I'm halfway done."
                show ayesha cunnilingus mouth_ahegao eyes_ahegao squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                pause 0.2
                show ayesha cunnilingus squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                "And I hear Ayesha moan and cry out, showing her appreciation for my efforts."
                "She keep on like that until the very last, when I'm utterly spent and just can't go on."
                show ayesha cunnilingus eyes_close mouth_pleasure
                "Afterwards, she purrs like a satisfied cat, stroking herself as she does so."
                ayesha.say "Mmm..."
                ayesha.say "That was something else, [hero.name]!"
                ayesha.say "I had no idea you could do things like that to my ass!"
                $ ayesha.love += 1
                $ ayesha.sub -= 2
                "I nod and smile, pleased to have been able to pleasure her in such a way."
                "The taste of her sweet perspiration still lingering on my tongue."
            else:
                "I turn my eyes back down to the task at hand, devoting all of my attention to Ayesha's ass."
                "My tongue works away tirelessly, and I ignore any hint of cramping or exhaustion."
                "I hear Ayesha begin to moan and cry at my efforts, which only serves to spur me on to do more."
                "And pretty soon her cries have transformed into actual screams of pure, unadulterated pleasure."
                show ayesha cunnilingus mouth_pleasure eyes_open
                ayesha.say "Ah...ah...ah..."
                ayesha.say "Oh fuck..."
                ayesha.say "[hero.name]..."
                ayesha.say "What are you doing to me?!?"
                ayesha.say "What are you doing to my ass?!?"
                ayesha.say "Whatever it is...don't stop!"
                $ ayesha.love += 1
                $ ayesha.sub += 2
                "My tongue caresses Ayesha's hole, circling it over and over again."
                "And it's then that she really loses her shit."
                "I feel her muscles tensing, and I press my face even closer against her hole."
                "For a moment, I actually think I'm going to suffocate myself with her groin."
                "But then I feel her entire body begin to buck and twitch."
                "Which tells me that she's about to cum."
                show ayesha cunnilingus mouth_ahegao eyes_ahegao squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                pause 0.2
                show ayesha cunnilingus squirt at startle(0.05, -10)
                pause 0.2
                show ayesha cunnilingus -squirt
                "And so I ride the entire thing out with my face pressed into Ayesha's ass."
                show ayesha cunnilingus eyes_close mouth_pleasure
                "Afterwards, she lays flat on her belly, utterly spent and unable to summon the will to speak."
                show ayesha cunnilingus eyes_semiclose mouth_smile
                "Instead she simply smiles at me, exhausted and laid wide open like never before."
                "Which tells me more than words ever could."
    hide ayesha cunnilingus
    return

label ayesha_fuck_date_choices_male:
    menu:
        "Missionary":
            call ayesha_fuck_date_missionary (0) from _call_ayesha_fuck_date_missionary
        "Doggy" if hero.sexperience >= 5:
            call ayesha_fuck_date_doggy (5) from _call_ayesha_fuck_date_doggy
        "Reverse Cowgirl" if hero.sexperience >= 10:
            call ayesha_fuck_date_reversecowgirl (10) from _call_ayesha_fuck_date_reversecowgirl
        "Cowgirl" if hero.sexperience >= 15:
            call ayesha_fuck_date_cowgirl (15) from _call_ayesha_fuck_date_cowgirl
    call stop_all_sfx from _call_stop_all_sfx_9
    return _return

label ayesha_fuck_date_reversecowgirl(sexperience_min):
    if game.week_day % 2 == 0:
        "Laid flat on my back, I put both hands on Ayesha's waist, guiding her backwards until she's straddling me."
        "She comes to me without the slightest hint of protest, looking back over her shoulder with a smile on her face."
        $ ASK_ANAL = False
        if ayesha.flags.anal and randint(0,ayesha.flags.anal) != 0 and ayesha.sub >= 25 and not ayesha.is_sex_slave:
            $ ASK_ANAL = True
            ayesha.say "Mmm..."
            ayesha.say "[hero.name]..."
            "I look up in surprise at the sound of Ayesha's voice."
            "And I raise my eyebrows, showing that she has my attention."
            ayesha.say "I...wanted to do it again..."
            ayesha.say "When we did it...up the other hole..."
            mike.say "You mean that you want anal?"
            "Ayesha's eyes light up at the mere mention of the word."
            ayesha.say "Yeah, [hero.name]."
            ayesha.say "That's what I want!"
        elif ayesha.flags.anal and randint(0,ayesha.flags.anal) != 0 and ayesha.is_sex_slave:
            $ ASK_ANAL = True
            ayesha.say "Master?"
            "I look up in surprise at the sound of Ayesha's voice."
            "And I raise a single eyebrow, intrigued to hear what she has to say."
            ayesha.say "Would you like to..."
            ayesha.say "To...put your cock in my ass again?"
            "My smile is slow in spreading across my face."
            "Not just because I'm delighted at the idea of doing just that."
            "But also because I just love the submissive nature of the request."
            ayesha.say "Please, Master - it felt SO good!"
        menu:
            "Fuck her ass" if hero.sexperience >= (sexperience_min + 5) or ayesha.flags.anal:
                if ASK_ANAL:
                    $ ayesha.love += 1
                    scene bg bedroom1
                show ayesha reversecowgirl out
                if FACIAL:
                    show ayesha reversecowgirl facial
                with fade
                "I could literally take Ayesha anyway that I want right now."
                "But a part of me can't help remembering how I've been massaging her knotted muscles up to now."
                "And I'm not a professor of anatomy, so feel free to correct me if I'm wrong."
                "But I'm pretty sure there are more muscles around one hole than the other down there."
                "So that's why I make sure that the tip of my cock is pointed towards her ass as she sits down atop me."
                show ayesha reversecowgirl ass
                ayesha.say "Oh..."
                ayesha.say "Oh, [hero.name]!"
                "I feel Ayesha tense a little as the head of my cock begins to push into her."
                "But she makes no attempt to wriggle free of my grip as gravity begins to take over."
                "Instead, the only movements that she makes are ones that actually speed the process."
                "And so she lowers herself onto me in a gradual and extremely pleasurable manner."
                "With every inch that Ayesha sinks down, I feel her muscles strain and protest."
                show ayesha reversecowgirl moan
                "The sensation is incredible, like being squeezed by a sensual fist the whole time."
                "But the feeling of those same muscles as they finally surrender is better still."
                "Ayesha lets out one last sigh of release as her buttocks touch my lap."
                "And I'm happy enough to let her rest there for a few moments as I enjoy the weight of her atop me."
                "But when I begin to move beneath her, I do so slowly and with a carefully measured force."
                "Sure enough, Ayesha begins to moan once more as I do so."
                "The sounds that she makes are almost perfectly timed with my own movements."
                "And so they serve as the perfect soundtrack for the sensations I'm feeling through my cock."
                "Which means that pretty soon, I start to lose track of what came first."
                "I don't know if Ayesha's panting because of what I'm doing to her."
                "Or if I'm pounding her ass on account of the noises that she's making!"
                "And likewise, I don't know which of us is responsible for it."
                "But I do know what I'm going to cum any time now!"
                call cum_reaction (ayesha, "anal", sexperience_min) from _call_cum_reaction_43
                if _return == "anal_inside":
                    show ayesha reversecowgirl moan
                    "With all of her weight pressing down on me from above, Ayesha's not going anywhere right now."
                    "And so I'm free to keep right on thrusting in and out of her until the very moment that I cum."
                    show ayesha reversecowgirl orgasm cum with vpunch
                    $ ayesha.love += 2
                    "As soon as I do so, her moans become louder still, peaking in an actual cry of sheer pleasure."
                    with vpunch
                    "But as she subsides from this, Ayesha's muscles seem to become limp and lifeless all at once."
                    "She sags backwards like a marionette with severed strings, and it's all I can do to catch her in time."
                    "I hold her as she pants helplessly, my cock still buried deep inside of her ass."
                elif _return == "anal_outside":
                    show sexinserts ayesha chest zorder 1 at center, zoomAt(1, (710, 770))
                    show sexinserts ayesha belly as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    "I have no idea what crazy moves I my body pulls off in the next couple of seconds."
                    show ayesha reversecowgirl out
                    "But somehow I manage to wriggle my cock out of Ayesha's ass, even with her weight atop me."
                    "She makes a shocked squealing sound as it pops out of her, glancing back over her shoulder as she does so."
                    $ ayesha.sub += 2
                    show ayesha reversecowgirl cum with vpunch
                    "Even so, my attention is totally absorbed in watching the effect of my cumming a second later."
                    show sexinserts ayesha chest cum zorder 1 at center, zoomAt(1, (710, 770))
                    with vpunch
                    pause 0.2
                    show sexinserts ayesha belly cum as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    with vpunch
                    "The entire load shoots up, striping Ayesha's chest and slowly running down towards her belly."
                    "All I can do is pant, desperately trying to catch my breath, as I watch."
                    hide sexinserts
                    hide bellycum
                $ ayesha.flags.anal += 1
            "Fuck her pussy":
                "All I can think about is the way that Ayesha's body seems to be softening in the moment."
                "Before she was stiff and in need of a massage to loosen up her knotted muscles."
                "But I can already feel that she's loosening up, almost melting at the touch of my hands."
                "And this makes me dwell on the effects my attentions must have had on what lies between her legs..."
                call check_condom_usage (ayesha) from _call_check_condom_usage_19
                if _return == False:
                    return "leave_without_gain"
                show ayesha reversecowgirl out
                if FACIAL:
                    show ayesha reversecowgirl facial
                with fade
                "Before I even have the chance to make a conscious decision, my hands make it for me."
                if CONDOM:
                    show ayesha reversecowgirl pussy condom
                else:
                    show ayesha reversecowgirl pussy
                "Ayesha yelps in surprise as she finds herself being pulled down and onto me."
                "And then even the sounds that she's making seem to melt, becoming a soft, sensual moan."
                "Which serves as the perfect accompaniment to the sensation that I'm feeling at the same time."
                "Her lips are warm, slick and offer almost no resistance as the head of my cock presses between them."
                "I could almost believe that the inside of her pussy was liquid too, it feels that soft."
                "And I could imagine pushing on forever, were it not for the sensation of her buttocks as she sits down in my lap."
                show ayesha reversecowgirl moan
                ayesha.say "Oh..."
                ayesha.say "Oh, [hero.name]..."
                ayesha.say "That feels SO good!"
                "I'm not about to argue with that statement."
                "Ayesha's weight is such that the sensation of her above me is incredible."
                "And the inside of her pussy is so soft and slick that it almost takes my breath away."
                "Even when she begins to ride me, it's almost like there's no resistance whatsoever."
                "I respond in kind, thrusting into and out of her, trying to keep myself in time."
                "Already this is starting to feel like a race, with Ayesha setting the pace and me trying to keep up."
                "But that's not to say that I'm failing to enjoy what she's doing either."
                "The need to step up my own efforts and match hers is a striking contrast to the softness of her insides."
                "And I can already feel my heart beating faster with every moment that passes."
                "But no matter how hard I push myself, the pleasure only becomes ever more intense."
                "So much so that I can't keep from losing it..."
                call cum_reaction (ayesha, "vaginal", sexperience_min) from _call_cum_reaction_44
                if _return == "vaginal_condom":
                    with vpunch
                    "Ayesha shows no signs of flagging, even as I lose myself inside of her."
                    with vpunch
                    "Instead she rides me to the very last, like some magnificent thoroughbred horse."
                    "I watch as she casts her hair this way and that, looking so much like a mane it's almost uncanny."
                    "And it's only when she finally stops moving that I realise the pounding in my ears is my own heartbeat."
                elif _return == "vaginal_outside":
                    show ayesha reversecowgirl out
                    show sexinserts ayesha chest zorder 1 at center, zoomAt(1, (710, 770))
                    show sexinserts ayesha belly as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    "Somehow the thought manages to occur to me that now is the time I need to pull out."
                    "And so, at the very last moment, I almost tear my cock out of Ayesha."
                    "She makes a sudden and surprised sound, which is cut off a second later."
                    $ ayesha.sub += 1
                    show ayesha reversecowgirl cum with vpunch
                    "Then she looks back over her shoulder as I cum straight up her front."
                    show sexinserts ayesha chest cum zorder 1 at center, zoomAt(1, (710, 770))
                    with vpunch
                    pause 0.2
                    show sexinserts ayesha belly cum as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    with vpunch
                    "The entire load shoots up, spattering Ayesha's chest and running down onto her belly."
                    "All I can do is pant, desperately trying to catch my breath, as I watch."
                    hide sexinserts
                    hide bellycum
                elif _return == "vaginal_inside_pill":
                    ayesha.say "Pill...pill!"
                    "In the heat of the moment, I almost fail to notice what Ayesha's saying."
                    $ ayesha.love += 1
                    show ayesha reversecowgirl cum orgasm with vpunch
                    "And so I actually shoot my load into her at the same moment her words make sense."
                    with vpunch
                    "I watch in silence as she casts her hair this way and that, riding my orgasm."
                    "And it's only when she finally stops moving that I realise the pounding in my ears is my own heartbeat."
                elif _return == "vaginal_inside_pregnant":
                    "All I need to see is Ayesha's hand as she traces the line of her rounded belly."
                    "It's both a reminder of our bond and permission to keep right on going."
                    show ayesha reversecowgirl cum orgasm with vpunch
                    $ ayesha.love += 1
                    "She cradles the curve of it as I lose myself inside of her, gasping at my efforts."
                    with vpunch
                    "And I don't think she's ever looked more beautiful than she does right now."
                elif _return == "vaginal_inside_happy":
                    $ ayesha.love += 5
                    show ayesha reversecowgirl cum orgasm with vpunch
                    $ ayesha.impregnate()
                    "I feel myself cumming a moment later, filling Ayesha with all that I have to give."
                    with vpunch
                    "But a moment later I feel dread in the pit of my stomach."
                    mike.say "Ayesha - we forgot the condom!"
                    "The feeling of dread becomes one of confusion, as she looks back over her shoulder at me."
                    "I can't make sense of the fact that she's actually smiling."
                    ayesha.say "Mmm..."
                    ayesha.say "Don't worry, [hero.name] - it's okay."
                    ayesha.say "Everything's okay..."
                elif _return == "vaginal_inside_mad":
                    ayesha.say "Ah shit - the condom!"
                    $ ayesha.sub += 5
                    show ayesha reversecowgirl cum with vpunch
                    $ ayesha.impregnate()
                    "Ayesha manages to say this at the exact same moment that I lose myself inside of her."
                    with vpunch
                    "And so what should be the culmination of all that passion and excitement is cut off in an instant."
                    mike.say "What the hell?"
                    mike.say "How could we forget?!?"
                    $ ayesha.love -= 10
                    "But all Ayesha can do is stare at me, as she shakes her head in disbelief."
    else:
        "I let her have her way, offering nothing in the way of resistance."
        "I never knew that being dominated could feel like this."
        "That being manhandled by an Amazon was such a thrill!"
        ayesha.say "Aww..."
        ayesha.say "Don't worry, baby."
        ayesha.say "I'll take good care of you - I promise!"
        "I nod eagerly as Ayesha mounts me and makes herself comfortable."
        "This is going to be quite an experience, I can feel it!"
        menu:
            "Fuck her ass" if hero.sexperience >= (sexperience_min + 5) or ayesha.flags.anal:
                "Tentatively, I put my hands on Ayesha's haunches."
                "She nods, encouraging me to get a firm grip."
                "I have no idea if this means that she wants me to assert myself."
                "Or whether she's just letting me know that I need to hold on tight!"
                "Whatever the meaning, there's no time to find out."
                show ayesha reversecowgirl out
                if FACIAL:
                    show ayesha reversecowgirl facial
                "And that's because Ayesha rises up and angles my cock a moment later."
                "I gasp at the sensation, waiting for what comes next."
                "And it's in that split-second window that the urge takes me."
                "I twist myself just so, just a fraction of an inch in a certain direction."
                "But it's enough to mean that Ayesha sits on my cock in just the right way..."
                show ayesha reversecowgirl ass
                ayesha.say "Whoa..."
                ayesha.say "And where do you think you're going, mister?!?"
                ayesha.say "I don't recall saying you could use the backdoor!"
                "By now I have my cock sandwiched between Ayesha's buttocks."
                "I know that she could stop me in my tracks if that's what she wants."
                "But instead, Ayesha cocks her head on one side and smiles down at me."
                ayesha.say "But that's okay."
                ayesha.say "You can be that bold with me, baby."
                ayesha.say "If that's what you want, you can have it..."
                "With that, Ayesha reaches down and guides my cock home."
                "She holds my eye the whole time too, her smile never fading."
                "Little by little, Ayesha helps me to push myself into her ass."
                "As you'd expect, her muscles are none too keen on the idea."
                "And they're that much stronger than normal, as you'd expect."
                "But Ayesha's as good as her word, helping me to conquer them."
                "Her face betrays every sensation she's feeling as she does so."
                "Mouth opening slowly, breath coming in ever more desperate gasps."
                "I can't see my own face, obviously."
                "But I'm guessing that it must be showing the same things as Ayesha's right now."
                "Maybe even more so, because I'm panting and gasping from the sensations I'm feeling."
                "Ayesha's the one in control, and it's the most amazing thing to experience."
                "I feel like all I have to do is lie back and let her take me where she wills."
                "But then she looks down at me, a pleading in her eyes."
                show ayesha reversecowgirl moan
                ayesha.say "Fuck me, [hero.name]!"
                ayesha.say "Make me cum!"
                "There's nothing in Ayesha's tone that makes her words a command."
                "All the same I feel myself stirring to do as she says."
                "It's like I can't help but do as she asks."
                "I feel my grip on her tightening, my body starting to move."
                "Ayesha nods with increasing desperation as I begin to thrust into her."
                "Her eyes close and she starts to moan with pleasure at my efforts."
                "I can't keep my pace slow or steady, I just launch myself into her."
                "Everything that I have goes into giving Ayesha what she wants."
                "And as I watch her reaction, it seem like energy well spent."
                "Ayesha's hands are roaming all over her body."
                "Squeezing and caressing, they explore her like they're on unfamiliar ground."
                "I can almost imagine that I'm the one directing them, feeling what they feel."
                "In fact, I'm so engrossed in watching them that I don't see Ayesha's head fall back."
                "So the first thing I know about her cumming is the groan that escapes her lips."
                "It's a primal sound of animal satisfaction, and it affects me deeply."
                "Maybe I was just on the brink myself."
                "Or maybe Ayesha just made me cum with that sound."
                "Whatever the reason - here it comes!"
                call cum_reaction (ayesha, "anal", sexperience_min) from _call_cum_reaction_45
                if _return == "anal_inside":
                    show ayesha reversecowgirl moan
                    "I don't even think of pulling out of Ayesha's ass before the end."
                    "Somehow it seems like the wrong thing to do, like I'd be shirking my duty."
                    "So I keep right on going, pounding away to the last like my life depends on it."
                    "Ayesha certainly seems to appreciate the effort too."
                    "She moans and gasps as I lose it, grinding herself down atop me."
                    "And I can feel the muscles of her ass squeezing me to the last."
                    show ayesha reversecowgirl orgasm cum with vpunch
                    $ ayesha.love += 2
                    "It's like they're trying to get every last drop out of me."
                    with vpunch
                    "Squeezing until the cum begins to seep out of Ayesha's ass around my cock."
                elif _return == "anal_outside":
                    show sexinserts ayesha chest zorder 1 at center, zoomAt(1, (710, 770))
                    show sexinserts ayesha belly as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    "Somehow I feel like I have to pull out before the end."
                    "I don't know if it's a need to assert myself."
                    "But part of me just knows I want to shoot my load onto Ayesha, rather than inside of her."
                    show ayesha reversecowgirl out
                    "I have no idea how I manage to do it, but somehow I pull my cock out of her ass."
                    "Ayesha moans and gasps, unable to keep me inside of her any longer."
                    $ ayesha.sub += 2
                    show ayesha reversecowgirl cum with vpunch
                    "And she keeps on making those same sounds as I spatter her body with cum a moment later."
                    show sexinserts ayesha chest cum zorder 1 at center, zoomAt(1, (710, 770))
                    with vpunch
                    pause 0.2
                    show sexinserts ayesha belly cum as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    with vpunch
                    "Ayesha writhes in the throes of her own orgasm as it runs down her breasts and her belly."
                    hide sexinserts
                    hide bellycum
                $ ayesha.flags.anal += 1
            "Fuck her pussy":
                "Tentatively, I put my hands on Ayesha's haunches."
                "She nods, encouraging me to get a firm grip."
                "I have no idea if this means that she wants me to assert myself."
                "Or whether she's just letting me know that I need to hold on tight!"
                "Whatever the meaning, there's no time to find out."
                "And that's because Ayesha rises up and angles my cock a moment later."
                call check_condom_usage (ayesha) from _call_check_condom_usage_20
                if _return == False:
                    return "leave_without_gain"

                show ayesha reversecowgirl out
                if FACIAL:
                    show ayesha reversecowgirl facial
                with fade
                "Back in the same position as before, Ayesha wastes no time at all."
                "She has a firm hold on my cock again, not letting it go this time."
                "And I'm more than happy to sit back and let her have her way with me!"
                ayesha.say "You like that, baby?"
                ayesha.say "You like it when I take control?"
                mike.say "Y...yeah, Ayesha!"
                mike.say "I love it!"
                "Ayesha smiles down at me, looking like a benevolent goddess."
                "Well, a benevolent and extremely horny goddess maybe!"
                "She's alternately stroking and squeezing my cock."
                "And I feel like I'm going to explode at any moment."
                "Suddenly and without warning, Ayesha leaps into action."
                show ayesha reversecowgirl pussy
                if CONDOM:
                    show ayesha reversecowgirl pussy condom
                "She presses the head of my cock against the lips of her pussy."
                "And at the same time, she pushes herself downwards too."
                "I gasp as I feel my cock rub along her soft, slick lips."
                "Ayesha's pussy tries to resist her for a moment."
                "But then it parts and I feel myself sinking into her."
                "Ayesha doesn't take it slowly, she simply sits down atop me."
                "This means her pussy swallows my cock whole in one smooth motion."
                "It feels like she's eating me up, and I'm helpless to resist."
                mike.say "Oh fuck..."
                mike.say "Ayesha..."
                mike.say "Your pussy...it's going to pull me in!"
                "Ayesha throws her head back and laughs."
                "The sound is deep and powerful."
                "Yet it sends an undeniable thrill through my whole body."
                ayesha.say "Don't worry."
                ayesha.say "I got you, baby."
                ayesha.say "Just lie back and let me have my way with you, okay?"
                ayesha.say "I can't promise I won't eat you alive."
                ayesha.say "But I do promise that you'll love every second of it!"
                "Good to her word, Ayesha starts to ride me a moment later."
                "And from then on, I feel like she's the one in total control."
                "All I can do is hold on as she grinds herself down onto me."
                "Ayesha's muscles move beneath her skin like coiled snakes."
                "And her limbs work me like a puppet, helpless to resist."
                "Ayesha's hands are roaming all over her body."
                "Squeezing and caressing, they explore her like they're on unfamiliar ground."
                "I can almost imagine that I'm the one directing them, feeling what they feel."
                show ayesha reversecowgirl moan
                "It's like we've swapped bodies and begun controlling each other in turn!"
                "I'm so engrossed in watching her hands that I don't see Ayesha's head fall back."
                "So the first thing I know about her cumming is the groan that escapes her lips."
                "It's a primal sound of animal satisfaction, and it affects me deeply."
                "Maybe I was just on the brink myself."
                "Or maybe Ayesha just made me cum with that sound."
                "Whatever the reason - here it comes!"
                call cum_reaction (ayesha, "vaginal", sexperience_min) from _call_cum_reaction_46
                if _return == "vaginal_condom":
                    "I don't even think of pulling out of Ayesha's pussy before the end."
                    "Somehow it seems like the wrong thing to do, like I'd be shirking my duty."
                    "Plus we're using a condom, so it's not like there's any danger involved either."
                    "So I keep right on going, pounding away to the last like my life depends on it."
                    "Ayesha certainly seems to appreciate the effort too."
                    with vpunch
                    "She moans and gasps as I lose it, grinding herself down atop me."
                    with vpunch
                    "And I can feel the muscles of her pussy squeezing me to the last."
                    with vpunch
                    "It's like they're trying to get every last drop out of me."
                    "Squeezing until the cum begins to seep out of Ayesha's pussy around my cock."
                elif _return == "vaginal_outside":
                    show sexinserts ayesha chest zorder 1 at center, zoomAt(1, (710, 770))
                    show sexinserts ayesha belly as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    "We didn't use a condom, so I know that have to pull out before the end."
                    "I don't know if it's just that, or a need to assert myself."
                    "But part of me just knows I want to shoot my load onto Ayesha, rather than inside of her."
                    show ayesha reversecowgirl out
                    "I have no idea how I manage to do it, but somehow I pull my cock out of her pussy."
                    "Ayesha moans and gasps, unable to keep me inside of her any longer."
                    $ ayesha.sub += 1
                    show ayesha reversecowgirl cum with vpunch
                    "And she keeps on making those same sounds as I spatter her ass with cum a moment later."
                    show sexinserts ayesha chest cum zorder 1 at center, zoomAt(1, (710, 770))
                    with vpunch
                    pause 0.2
                    show sexinserts ayesha belly cum as bellycum zorder 2 at center, zoomAt(1, (-120, 1000))
                    with vpunch
                    "Ayesha writhes in the throes of her own orgasm as it runs down her breasts and her belly."
                    hide sexinserts
                    hide bellycum
                elif _return == "vaginal_inside_pill":
                    ayesha.say "Cum in me, please?"
                    ayesha.say "I'm on the pill - remember?"
                    "I don't even think of pulling out of Ayesha's pussy before the end."
                    "Somehow it seems like the wrong thing to do, like I'd be shirking my duty."
                    "Plus she just reminded me she's on the pill, so it's not like there's any danger involved either."
                    "So I keep right on going, pounding away to the last like my life depends on it."
                    "Ayesha certainly seems to appreciate the effort too."
                    $ ayesha.love += 1
                    show ayesha reversecowgirl cum orgasm with vpunch
                    "She moans and gasps as I lose it, grinding herself down atop me."
                    with vpunch
                    "And I can feel the muscles of her pussy squeezing me to the last."
                    with vpunch
                    "It's like they're trying to get every last drop out of me."
                    "Squeezing until the cum begins to seep out of Ayesha's pussy around my cock."
                elif _return == "vaginal_inside_pregnant":
                    ayesha.say "Cum in me, please?"
                    ayesha.say "You already knocked me up!"
                    "I don't even think of pulling out of Ayesha's pussy before the end."
                    "Somehow it seems like the wrong thing to do, like I'd be shirking my duty."
                    "And she's right to remind me she's already pregnant, so it's not like there's any danger involved either."
                    "So I keep right on going, pounding away to the last like my life depends on it."
                    "Ayesha certainly seems to appreciate the effort too."
                    show ayesha reversecowgirl cum orgasm with vpunch
                    $ ayesha.love += 1
                    "She moans and gasps as I lose it, grinding herself down atop me."
                    with vpunch
                    "And I can feel the muscles of her pussy squeezing me to the last."
                    with vpunch
                    "It's like they're trying to get every last drop out of me."
                    "Squeezing until the cum begins to seep out of Ayesha's pussy around my cock."
                elif _return == "vaginal_inside_happy":
                    ayesha.say "Don't stop now!"
                    ayesha.say "Cum in me - please!"
                    "I'm so used to doing as Ayesha tells me that I just go along with it."
                    "So I keep right on going, pounding away to the last like my life depends on it."
                    "Ayesha certainly seems to appreciate the effort too."
                    show ayesha reversecowgirl cum orgasm with vpunch
                    "She moans and gasps as I lose it, grinding herself down atop me."
                    with vpunch
                    "And I can feel the muscles of her pussy squeezing me to the last."
                    with vpunch
                    "It's like they're trying to get every last drop out of me."
                    $ ayesha.love += 5
                    $ ayesha.impregnate()
                    "Squeezing until the cum begins to seep out of Ayesha's pussy around my cock."
                    "It's only then that I realise what I've done."
                    "I just came inside Ayesha without a condom!"
                    "She seems satisfied, even elated with this turn of events."
                    "But I'm already beginning to panic!"
                elif _return == "vaginal_inside_mad":
                    ayesha.say "You have to pull out!"
                    ayesha.say "You have to pull out now!"
                    "For the first time tonight, I don't do as Ayesha tells me."
                    "And the consequences are both real and instant."
                    "Ayesha squirms and wriggles, trying to clamber off me."
                    $ ayesha.sub += 5
                    show ayesha reversecowgirl cum with vpunch
                    $ ayesha.impregnate()
                    "But it's too late, as I shoot my load into her a second later."
                    with vpunch
                    "She moans and whimpers, unable to escape the effect it has on her."
                    with vpunch
                    "Ayesha visibly sags as I fill her pussy, her eyes downcast."
                    "Afterwards she crawls off me, head hanging low."
                    "Neither of us says a word, too engrossed in our own thoughts."
                    $ ayesha.love -= 10
                    "Nobody needs to put into words just how badly we fucked up."
        "If she was a hungry lioness when we started out, Ayesha's a sleepy kitten afterwards."
        "She lets my cock slide out of her and then stretches her body atop mine."
        "I can't actually tell if she's sighing or purring as she does so."
        "But either way the sound is more than pleasant to my ears."
        "Somehow letting Ayesha take the lead doesn't leave me feeling emasculated."
        "Quite the opposite in fact."
        "It makes me feel like I'm a kind of desirable prize."
        "Something that this amazing Amazon of a girl wants so badly."
        "It's a great feeling, making me all warm and fuzzy inside."
        "And I'm happy to just lie there, stroking Ayesha's hair as she falls asleep."
    return

label ayesha_fuck_date_doggy(sexperience_min):
    $ ASK_ANAL = False
    "Ayesha stands there on her hands and knees, and I feel myself swallow at the mere sight of her."
    "Our eyes locked as she regards me like a hungry big cat that's ready to pounce."
    "Ayesha raises a hand, beckoning me towards her with just one finger."
    "And there's no way that I could hope to resist her call, even if I wanted to!"
    if ayesha.flags.anal and randint(0,ayesha.flags.anal) != 0 and ayesha.sub >= 25 and not ayesha.is_sex_slave:
        $ ASK_ANAL = True
        ayesha.say "Erm, [hero.name]..."
        mike.say "Ah...yeah, Ayesha?"
        "And I raise my eyebrows, rather than offering a response in kind."
        ayesha.say "I...I want you to..."
        ayesha.say "To do me that way again..."
        "It takes a moment for it to dawn on me what Ayesha's actually asking for."
        mike.say "You...you mean when we did anal?"
        "Ayesha's eyes light up at the mere mention of the word."
        "But at the same time, she looks almost ashamed at her eagerness."
        ayesha.say "Yeah, [hero.name]."
        ayesha.say "I've been thinking about it all the time since then!"
    elif ayesha.flags.anal and randint(0,ayesha.flags.anal) != 0 and ayesha.is_sex_slave:
        $ ASK_ANAL = True
        ayesha.say "Master?"
        "I watch as Ayesha's hand begins to stroke her buttocks."
        ayesha.say "Would it please you to take me up the ass tonight?"
        ayesha.say "Because I do so love the thought of it."
        ayesha.say "Of having your cock fuck my ass..."
        "I can't help but lick my lips at the way Ayesha confesses all of this."
        "And I can already feel my cock stiffening at the picture her words paint for me."
        mike.say "Where do you get off asking me for what YOU want?"
        mike.say "Did you forget just who the master is around here?"
        "Ayesha's eyes are suddenly wide with horror as she realises what she's done."
        "She shakes her head, trying to assure me that I've misinterpreted her words."
        ayesha.say "No, Master..."
        ayesha.say "Please, I would never..."
        mike.say "Be quiet, and I'll give you what you want."
        mike.say "But I'll fuck your ass so hard that you'll regret getting it!"
    menu:
        "Fuck her ass" if hero.sexperience >= (sexperience_min + 5) or ayesha.flags.anal:
            if ASK_ANAL:
                $ ayesha.love += 1
            scene bg bedroom1
            show ayesha doggy
            with fade
            "Almost as soon as I clap my hands on Ayesha's buttocks, I can feel that she wants it badly."
            "I swear that I sense a shiver run through her entire body as she pushes her ass towards me."
            "And I hardly need to as much as part her cheeks as she spreads herself before me too."
            "But that doesn't mean that her ass is as willing to surrender to me as Ayesha is herself."
            "And I feel the natural resistance of her muscles the very moment that the tip touches her ring."
            "Not that it discourages me in the slightest, as I can already feel the thrill of the challenge take hold."
            show ayesha doggy anal
            if persistent.xray:
                show ayesha doggy xray
            "I respond by making my presence known, thrusting my cock forwards."
            "At the same time, I pull Ayesha backwards and onto me."
            "What I manage to actually get inside of her is no more than an inch at the most."
            "But from what I feel and the sound that she makes, I know that we're making a damn good start."
            "So before Ayesha can recover, I force myself in another inch."
            "This time there's no mistaking the effect I'm having on her."
            "Ayesha cries out, almost screaming at the pleasure that she's feeling."
            "I see her hands grab at the bedclothes, as if hanging on for dear life."
            "Again I follow this with another thrust into her, inching my cock inside."
            "Ayesha lets out a long, low moan of sheer surrender as I do so."
            show ayesha doggy pleasure
            "This means that by the time I can go no deeper into her, she's completely at my mercy."
            "But it's not like I've been simply watching her defences crumble all this time."
            "The effort has reduced me almost to the state of a mindless, rutting animal."
            "All I can think of is the moment, of what I'm doing to Ayesha."
            "By now, I couldn't even slow myself down if I tried."
            "And actually stopping would be impossible."
            "I wonder if this is how it feels to be a dumb beast in the middle of the mating season."
            "Because nothing else seems to make sense to me right now, other than losing myself over Ayesha..."
            call cum_reaction (ayesha, "anal", sexperience_min) from _call_cum_reaction_47
            if _return == "anal_inside":
                "Finally, I feel myself pushing her down onto the bed, as if I need to pin her in place."
                "Ayesha squirms beneath me as I put the very last of my strength into the effort."
                show ayesha doggy creampie with hpunch
                $ ayesha.love += 1
                $ ayesha.sub += 1
                "And then I cum, with my cock buried as deep into her ass as I can hope to get it."
                with hpunch
                "Ayesha groans as I fill her, surrendering to the moment and my climax all at once."
                with hpunch
                "I watch as the cum begins to seep out of her around the shaft of my cock."
                "And as I do so, her groans fade into the sound of her gasping for breath."
            elif _return == "anal_outside":
                show ayesha doggy -anal angry
                "Ayesha squirms and wriggles as I yank my cock out of her ass."
                "The sounds that she makes are half gasp of surprise and half whine of protest."
                "But I don't let them stop me for as much as a second."
                with hpunch
                "Without me holding her up, Ayesha all but collapses onto the bed."
                show ayesha doggy pleasure cumshot with hpunch
                "And as she does so, I shoot my load all over her."
                show ayesha doggy -cumshot cum onbody dickcum with hpunch
                $ ayesha.sub += 2
                "It spatters her back, buttocks and thighs with sticky, white lines."
                "The sight makes me feel strangely like I've marked my territory."
                "And that in turn fills me with a warm feeling of satisfaction."
            $ ayesha.flags.anal += 1
        "Fuck her pussy":
            scene bg bedroom1
            show ayesha doggy
            with fade
            "No sooner have I put my hands on Ayesha's buttocks than I can see the object of my desires between them."
            "As she moves in sympathy with my touch, my eyes fall upon the soft folds of her pussy, hidden from sight until now."
            "And even with the subdued lighting, I can see that those lips are glistening in anticipation of what's to come."
            "A sight which makes me lick my own as I get ready for the same thing..."
            call check_condom_usage (ayesha) from _call_check_condom_usage_21
            if _return == False:
                return "leave_without_gain"
            if CONDOM:
                show ayesha doggy condom
            "Putting my hands on Ayesha's buttocks again, I take a firmer grip than before."
            "I squeeze her cheeks, enjoying the sensation of the shapely muscles beneath Ayesha's skin."
            ayesha.say "Mmm..."
            ayesha.say "Be careful, [hero.name]."
            ayesha.say "You're not checking to see if I'm ripe!"
            mike.say "I don't know about picking, Ayesha."
            mike.say "But I reckon you're ready for a good plucking!"
            "Sure, it's a cheesy line, and I'd have winced at it under any other circumstances."
            "But it's the best I can come up with at such short notice."
            "And anyway, it's only supposed to distract Ayesha."
            "Which it does, long enough for me to get away with what I do next."
            show ayesha doggy vaginal pleasure
            if persistent.xray:
                show ayesha doggy xray
            "Thrusting my cock forward at the same time as I pull Ayesha back, I bury myself in her."
            "The angle is almost perfect, and as she's more than willing, I meet no real resistance."
            "All of which means that I'm as deep into her as I can go before she's done shaking her head at my awful pun."
            "Ayesha's exasperated chuckles turn instantly into a moan of surprise."
            "But there's not the slightest hint of either alarm or discomfort in the noise she's making."
            "Instead she's pulled into the moment by the sensation of me entering her."
            "I see Ayesha's eyes close and her lips pucker into a circle."
            "They look so good to me as I glance over her shoulder, reminding me of those down below."
            "As if in response to this thought, I begin to thrust into Ayesha with fresh energy."
            "My hands work their way up from her ass, coming to rest in the small of her back."
            "And little by little, I push her down onto the bed beneath me."
            "Ayesha's cries become higher as I do this, almost turning into wails."
            "But she shows no sign of it being too much or wanting me to stop for as much as in instant."
            "Instead she nods her head with an almost furious motion, willing me on to the very end."
            "By now, my hands are all but pinning her to the bed."
            "And all of my weight seems to be behind my cock as it pounds away at her."
            "The motion, the feeling of her pussy and the sounds that she's making are just too much."
            "I'm going to cum any moment, I can feel it!"
            call cum_reaction (ayesha, "vaginal", sexperience_min) from _call_cum_reaction_48
            if _return == "vaginal_condom":
                "The fact that I'm wearing protection means that I can keep right on until the very end."
                show ayesha doggy creampie with hpunch
                "And that's exactly what I do, leaning my entire body onto Ayesha as I finally cum."
                with hpunch
                "This means that I couldn't get any deeper into her if I tried."
                with hpunch
                "But as she's pinned under me, all she can do is ride it out, taking everything that I have to give."
                "Afterwards, Ayesha remains almost flattened to the bed and panting as I pull out of her."
                "Her face looks flushed and I can see cum already running down the inside of her thighs."
            elif _return == "vaginal_outside":
                show ayesha doggy -vaginal
                "With Ayesha flattened to the mattress, I finally let go of her and pull my cock out of her pussy."
                "She makes a sound that's more like an absence than anything else, but stays right where she is."
                show ayesha doggy cumshot with hpunch
                if not CONDOM:
                    "Which means that I shoot my load over her back and buttocks, striping her like a zebra in negative."
                    show ayesha doggy -cumshot dickcum cum onbody with hpunch
                    $ ayesha.sub += 1
                "She looks back at me over her shoulders, her cheeks red and eyes wide."
                with hpunch
                "Neither of us speaks as much as a word, still gasping for breath."
                "But the smile on Ayesha's face is more than enough to make me return the gesture."
            elif _return == "vaginal_inside_pill":
                ayesha.say "Don't...stop..."
                ayesha.say "Pill!"
                "Ayesha's reminder comes out of the blue, just as I was thinking of pulling out."
                "In the confusion of it all, I totally forgot that she's on the pill right now!"
                "And that means I can keep right on until the very end."
                show ayesha doggy creampie ahegao with hpunch
                $ ayesha.love += 1
                "So leaning my entire body onto Ayesha, I finally cum."
                with hpunch
                "I couldn't get any deeper into her if I tried."
                with hpunch
                "Pinned under me, all she can do is ride it out and take all that I give her."
                "Ayesha remains almost flattened to the bed, panting as I finally pull out of her."
                "Her cheeks are red, her breath coming in gasps, and cum is already running down the inside of her legs."
            elif _return == "vaginal_inside_pregnant":
                ayesha.say "I'm pregnant..."
                ayesha.say "Keep...on...going!"
                "I shake my head in amusement at Ayesha's reminder, knowing how unnecessary it is."
                "The weight of her swelling belly has been a constant presence throughout the whole thing."
                "In fact, it's something that I find oddly arousing to see on her too!"
                show ayesha doggy creampie ahegao with hpunch
                $ ayesha.love += 1
                "But I do ease up just a little as I cum inside of her, aware of her condition."
                with hpunch
                "Ayesha remains almost flattened to the bed, panting as I finally pull out of her."
                "Her cheeks are red, her breath coming in gasps, and cum is already running down the inside of her legs."
            elif _return == "vaginal_inside_happy":
                "As I make to pull out of Ayesha, her head snaps around and she looks me straight in the eye."
                "I'm so surprised by this, that I almost freeze, all thought of what I was doing gone in an instant."
                ayesha.say "Oh no - don't you dare!"
                show ayesha doggy creampie ahegao with hpunch
                $ ayesha.impregnate()
                $ ayesha.love += 5
                "I cum perhaps a second after she's issued what I can only think was an actual threat!"
                ayesha.say "Oh, shit...yeah...that's it!"
                with hpunch
                "I feel myself filling Ayesha with all that I have to give."
                with hpunch
                "But I'm still confused as to what just happened and why..."
            elif _return == "vaginal_inside_mad":
                $ ayesha.sub += 5
                show ayesha doggy creampie angry with hpunch
                $ ayesha.impregnate()
                ayesha.say "Oh...fuck..."
                ayesha.say "That's what I needed..."
                $ ayesha.love -= 10
                ayesha.say "Oh shit - the rubber!"
                mike.say "Oh shit times ten!"
                with hpunch
                "I feel myself filling Ayesha with all that I have to give."
                with hpunch
                "But the sensation is irreparably tainted by the knowledge of what's just happened..."
    return

label ayesha_fuck_date_missionary(sexperience_min):
    "And as we struggle to complete the job, we become almost helplessly tangled in the act."
    "Somehow, and I have no idea exactly how, the mess that we're in manages to resolve itself."
    "Maybe it's the sensation of being horizontal atop Ayesha."
    "Or perhaps it's the incentive of her naked skin against my own."
    "But whatever the reason, I can feel my heart begin to hammer in my chest."
    "Well, that and the fact that my cock is rock-hard for her right now!"
    "All I want is to take things to the next level with Ayesha."
    "But first I need to decide just what's going to go where..."
    $ ASK_ANAL = False
    if ayesha.flags.anal and randint(0, ayesha.flags.anal) != 0 and ayesha.sub >= 25 and not ayesha.is_sex_slave:
        ayesha.say "Mmm..."
        ayesha.say "[hero.name]..."
        "I look down in surprise at the sound of Ayesha's voice."
        "And I raise my eyebrows, rather than offering a response in kind."
        ayesha.say "I...I really liked it last time."
        ayesha.say "When you...you know..."
        mike.say "You mean when we did anal?"
        "Ayesha nods almost frantically at the mere mention of the word."
        ayesha.say "Yeah, that's it, [hero.name]."
        ayesha.say "Please - it felt SO good!"
        $ ASK_ANAL = True
    elif ayesha.flags.anal and randint(0, ayesha.flags.anal) != 0 and ayesha.is_sex_slave:
        ayesha.say "M...Master?"
        "I look down in surprise at the sound of Ayesha's voice."
        "And I raise my eyebrows, rather than offering a response in kind."
        ayesha.say "Would...would it please you to..."
        ayesha.say "T...to take me up the ass again?"
        "I can't help cracking a smile at the request."
        "Not only because I'm delighted at the idea of doing just that."
        "But also because I'm turned-on by the sight of Ayesha actually asking for it in such a demure way."
        ayesha.say "Please, Master - it felt SO good!"
        $ ASK_ANAL = True
    menu:
        "Fuck her ass" if hero.sexperience >= (sexperience_min + 5) or ayesha.flags.anal:
            if ASK_ANAL:
                $ ayesha.love += 1
            show ayesha missionary anal with fade
            "I don't know why it should be like this."
            "But as I line myself up to sink my cock into Ayesha's ass, it just feels so right."
            "And as she watches me, I'm pretty sure that I can see the same thing in her eyes too."
            "As I feel the head push between Ayesha's buttocks, she lets out a little whimper."
            "It's nowhere near enough to make me think that she doesn't want this or to deter me."
            "Instead it only serves to spur me on, as I know how much she's anticipating what comes next."
            "Even the muscles of her ass seem to quiver at the touch of my cock."
            "And while there's still the same level of resistance as there should be, I can still find my way inside."
            "Ayesha lets out another whimper as I begin to sink ever deeper into her."
            "But as I do so, the sound slowly turns into what can only be described as a moan of pleasure."
            "And by the time I'm inside of her as far as I can go, she's almost panting at the sensation."
            ayesha.say "Ah...ah..."
            ayesha.say "Oh god..."
            ayesha.say "I wish you could...go deeper!"
            "Ayesha's not alone in wanting that."
            "If I could, then I'd keep on going forever!"
            "But all that I can really do is to begin slowly thrusting in and out of her."
            "And while it might not be what she wished for, it's still enough to leave her speechless once again."
            "Ayesha's power of speech fades away, and in its place, the moans of pleasure return."
            "Every time I push into her, the sound she makes is almost, but not quite a word."
            "What I'm doing to her seems to be enough to reduce Ayesha to a state of helpless confusion."
            "Her entire being is swallowed up by the act of being taken in this manner."
            "And all she can do is simply lay there and take everything that I have to give."
            "The very last of that being the climax that I can feel building inside of me right now!"
            call cum_reaction (ayesha, "anal", sexperience_min) from _call_cum_reaction_49
            if _return == "anal_inside":
                show ayesha missionary cum with hpunch
                "By the time that I cum, my cock feels like I couldn't pull it out if I tried."
                with hpunch
                "And all that I want to do is keep right on pounding Ayesha's ass to the very end."
                with hpunch
                "So that's exactly what I do, pushing myself to the absolute limit and expending all that I have left."
                with hpunch
                "The very same moment that I actually cum, Ayesha falls silent for the first time tonight."
                "I see her eyes roll back into their sockets and her head flop backwards onto the bed."
                "The only thing that convinces me she's still alive is the sound of her gasping for breath."
                "That is when I can hear it over my own laboured breathing."
                $ ayesha.love += 1
                $ ayesha.sub += 1
            elif _return == "anal_outside":
                "I keep on pushing into Ayesha with all the strength that I have left, showing no sign of letting up."
                "Then, at the very last possible minute, I pull out of her without a moment's warning."
                show ayesha missionary masturbate out
                "I see Ayesha's eyes open wide with surprise at the sensation, her mouth gape in sudden shock."
                "But by then it's far too late to be able to stop what's already been set in motion."
                show ayesha missionary cum with hpunch
                $ ayesha.sub += 2
                "And I shoot my load straight over Ayesha's face and chest."
                "The sight of it striping her features and running down over her breasts is something else."
                with hpunch
                "Almost as good as the feeling that I got from actually being inside of her."
            $ ayesha.flags.anal += 1
        "Fuck her pussy":
            "I'm not afraid of throwing a curve ball in this kind of situation or when I feel the time is right."
            "But sometimes it just feels like the right decision to keep things simple, which goes for the pleasures too."
            "And so I make sure that my cock is perfectly lined up with the lips of Ayesha's pussy."
            "Already able to imagine the sensation of sinking into her as deep as I can go."
            call check_condom_usage (ayesha) from _call_check_condom_usage_22
            if _return == False:
                return "leave_without_gain"
            show ayesha missionary vaginal
            if CONDOM:
                show ayesha missionary condom
            with fade
            "Ayesha bites her lip as I begin to rub the tip of my cock against her lips."
            "At first I can't help worrying that this is a sign of pain or discomfort on her part."
            "But then I realise that what I can see in her eyes is actually sheer anticipation."
            "And so I push on, gently and yet firmly, feeling her part at my urging."
            "For all that I want to rush things, to get inside of Ayesha as fast as possible, I somehow resist."
            "Instead I make sure that my progress is almost slow enough to be aching as it goes."
            "I know that I'm succeeding when she stops biting her lip."
            show ayesha missionary mouth_pleasure
            "And instead, her mouth opens into a silent, gasping circle."
            "Only then do I start to move with more speed, increasing it a little at a time."
            "As I do so, I'm sure to keep a keen eye on Ayesha's face, watching for her reaction."
            "And sure enough, I see her mouth open even wider, almost becoming a silent scream."
            "I feel Ayesha's hand reach down between her legs, searching for her pussy."
            "And once there, her fingers try to spread the lips even wider than they already are."
            "What else can that mean, apart from being a sign that she wants me to go deeper still?"
            "I do all that I can to make that happen, thrusting into her with more intensity than ever before."
            show ayesha missionary eyes_close
            "A moment later, Ayesha's breasts are in the palms of my hands, and I'm squeezing them mercilessly."
            "Her tongue darts out to find my mouth too, as if we must be connected in every way possible."
            "By now I'm pounding away at Ayesha with what feels like all the strength I can muster."
            "And with any other girl, I'd be getting afraid that it was too much for them to handle."
            "But Ayesha just takes all that I have to give and demands more."
            "The problem is that while she might have the stamina of a racehorse, I don't!"
            show ayesha missionary mouth_ahegao
            call cum_reaction (ayesha, "vaginal", sexperience_min) from _call_cum_reaction_50
            if _return == "vaginal_condom":
                "It's not a problem though, as we remembered to use protection before we got started."
                with hpunch
                "And so Ayesha's free to squeeze the last few moments out of me as only she can."
                with hpunch
                "Not that I'm complaining, as the feeling is almost beyond the power of words to describe."
                with hpunch
                "We stay entangled in each other until the very end of it all."
                "And when it's over, we still remain wrapped tightly together."
                "Neither of is wanting to be the first to let go."
            elif _return == "vaginal_outside":
                "As strong as Ayesha might be, she doesn't have the muscle to keep me inside of her."
                "Especially when I'm not wearing a condom, and I'm not eager to become a daddy either!"
                "The moment my cock slides out of her, Ayesha moans in disappointment."
                show ayesha missionary masturbate out
                $ ayesha.sub += 1
                "But I'm too caught up in the moment to be able to offer her any kind of comfort."
                show ayesha missionary cum with hpunch
                "Well, there's that and the fact that I can't tear my eyes away as I cum over her."
                "I pant and gasp as I watch lines of white being painted across the exquisite curves of her skin."
            elif _return == "vaginal_inside_pill":
                ayesha.say "I'm on the...pill!"
                ayesha.say "So don't you...dare...stop!"
                "I don't need to be told something like that twice."
                $ ayesha.love += 1
                show ayesha missionary cum with hpunch
                "And so I keep right on going, filling Ayesha as I cum."
                with hpunch
                "She seems to love every moment of it too, clinging to me as if for dear life the whole time."
                with hpunch
                "Afterwards, she collapses, finally satisfied as the semen is already beginning to seep back out of her."
            elif _return == "vaginal_inside_pregnant":
                ayesha.say "I'm pregnant...remember!"
                ayesha.say "So you can cum in me all you want..."
                "I feel the smile that spreads across my face at Ayesha's words, mirroring her own."
                "It's a small perk that comes with the miracle of creating a new life with her."
                $ ayesha.love += 1
                show ayesha missionary cum with hpunch
                "And so I keep right on going, filling Ayesha as I cum."
                with hpunch
                "She seems to love every moment of it too, clinging to me as if for dear life the whole time."
                with hpunch
                "Afterwards, she collapses, finally satisfied as the semen is already beginning to seep back out of her."
            elif _return == "vaginal_inside_happy":
                mike.say "Ayesha..."
                mike.say "You have to let go of me..."
                mike.say "Now, before it's too..."
                "For all of the pleading that I do, Ayesha doesn't budge as much as an inch."
                "Instead she holds me as tight as she can, those powerful limbs keeping me in her clutches."
                $ ayesha.love += 5
                show ayesha missionary cum with hpunch
                $ ayesha.impregnate()
                "I lose myself inside of her a moment later, but the thrill is dampened by what she's just done."
                with hpunch
                "And even as Ayesha rides out the last moments of my climax, I'm already thinking of the consequences..."
            elif _return == "vaginal_inside_mad":
                ayesha.say "Oh...shit..."
                ayesha.say "Yes...yes..."
                ayesha.say "Fuck - the rubber!"
                $ ayesha.love -= 10
                $ ayesha.sub += 5
                show ayesha missionary cum with hpunch
                $ ayesha.impregnate()
                "I cum almost the very same second that Ayesha's eyes open wide with horror."
                with hpunch
                "Lost in the moment, neither of us remembered that I'm riding Ayesha bareback right now."
                "And now all we can do is look at each other in stunned silence as the reality hits home."
    return

label ayesha_fuck_date_cowgirl(sexperience_min):
    scene ayesha cowgirl
    show ayesha cowgirl pose3
    with fade
    "Laid flat on my back, I put both hands on Ayesha's waist, guiding her until she's straddling me."
    "She comes to me without the slightest hint of protest, looking down to me with a smile on her face."
    $ ASK_ANAL = False
    if ayesha.flags.anal and randint(0, ayesha.flags.anal) != 0 and ayesha.sub >= 25 and not ayesha.is_sex_slave:
        ayesha.say "Mmm..."
        ayesha.say "[hero.name]..."
        "I look up in surprise at the sound of Ayesha's voice."
        "And I raise my eyebrows, showing that she has my attention."
        ayesha.say "I...wanted to do it again..."
        ayesha.say "When we did it...up the other hole..."
        mike.say "You mean that you want anal?"
        "Ayesha's eyes light up at the mere mention of the word."
        ayesha.say "Yeah, [hero.name]."
        ayesha.say "That's what I want!"
        $ ASK_ANAL = True
    elif ayesha.flags.anal and randint(0, ayesha.flags.anal) != 0 and ayesha.is_sex_slave:
        ayesha.say "Master?"
        "I look up in surprise at the sound of Ayesha's voice."
        "And I raise a single eyebrow, intrigued to hear what she has to say."
        ayesha.say "Would you like to..."
        ayesha.say "To...put your cock in my ass again?"
        "My smile is slow in spreading across my face."
        "Not just because I'm delighted at the idea of doing just that."
        "But also because I just love the submissive nature of the request."
        ayesha.say "Please, Master - it felt SO good!"
        $ ASK_ANAL = True
    menu:
        "Fuck her ass" if hero.sexperience >= (sexperience_min + 5) or ayesha.flags.anal:
            $ ayesha.flags.anal += 1
            if ASK_ANAL:
                $ ayesha.love += 1
            "I could literally take Ayesha anyway that I want right now."
            "But a part of me can't help remembering how I've been massaging her knotted muscles up to now."
            "And I'm not a professor of anatomy, so feel free to correct me if I'm wrong."
            "But I'm pretty sure there are more muscles around one hole than the other down there."
            "So that's why I make sure that the tip of my cock is pointed towards her ass as she sits down atop me."
            ayesha.say "Oh..."
            show ayesha cowgirl anal pose1
            ayesha.say "Oh, [hero.name]!"
            "I feel Ayesha tense a little as the head of my cock begins to push into her."
            "But she makes no attempt to wriggle free of my grip as gravity begins to take over."
            "Instead, the only movements that she makes are ones that actually speed the process."
            "And so she lowers herself onto me in a gradual and extremely pleasurable manner."
            "With every inch that Ayesha sinks down, I feel her muscles strain and protest."
            show ayesha cowgirl pose2
            "The sensation is incredible, like being squeezed by a sensual fist the whole time."
            "But the feeling of those same muscles as they finally surrender is better still."
            "Ayesha lets out one last sigh of release as her buttocks touch my lap."
            show ayesha cowgirl pose3 pleasure
            "And I'm happy enough to let her rest there for a few moments as I enjoy the weight of her atop me."
            "But when I begin to move beneath her, I do so slowly and with a carefully measured force."
            show ayesha cowgirl pose3
            pause 0.35
            show ayesha cowgirl pose2
            pause 0.35
            show ayesha cowgirl pose1
            pause 0.25
            show ayesha cowgirl pose2
            pause 0.25
            show ayesha cowgirl pose3 with vpunch
            "Sure enough, Ayesha begins to moan once more as I do so."
            "The sounds that she makes are almost perfectly timed with my own movements."
            show ayesha cowgirl pose3
            pause 0.35
            show ayesha cowgirl pose2
            pause 0.35
            show ayesha cowgirl pose1
            pause 0.25
            show ayesha cowgirl pose2
            pause 0.25
            show ayesha cowgirl pose3 with vpunch
            "And so they serve as the perfect soundtrack for the sensations I'm feeling through my cock."
            "Which means that pretty soon, I start to lose track of what came first."
            show ayesha cowgirl pose3
            pause 0.25
            show ayesha cowgirl pose2
            pause 0.25
            show ayesha cowgirl pose1
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose3 with vpunch
            "I don't know if Ayesha's panting because of what I'm doing to her."
            "Or if I'm pounding her ass on account of the noises that she's making!"
            show ayesha cowgirl pose3
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose1
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose3 with vpunch
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose1
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose3 with vpunch
            "And likewise, I don't know which of us is responsible for it."
            "But I do know what I'm going to cum any time now!"
            call cum_reaction (ayesha, "anal", sexperience_min) from _call_cum_reaction_205
            if _return == "anal_inside":
                "With all of her weight pressing down on me from above, Ayesha's not going anywhere right now."
                show ayesha cowgirl pose3
                pause 0.25
                show ayesha cowgirl pose2
                pause 0.25
                show ayesha cowgirl pose1
                pause 0.15
                show ayesha cowgirl pose2
                pause 0.15
                show ayesha cowgirl pose3 creampie with vpunch
                "And so I'm free to keep right on thrusting in and out of her until the very moment that I cum."
                show ayesha cowgirl pose2 creampie ahegao with vpunch
                "As soon as I do so, her moans become louder still, peaking in an actual cry of sheer pleasure."
                show ayesha cowgirl pose3 creampie with vpunch
                "But as she subsides from this, Ayesha's muscles seem to become limp and lifeless all at once."
                "She sags backwards like a marionette with severed strings, and it's all I can do to catch her in time."
                "I hold her as she pants helplessly, my cock still buried deep inside of her ass."
                $ ayesha.love += 1
                $ ayesha.sub += 1
            elif _return == "anal_outside":
                show sexinserts ayesha chest zorder 1 at center, zoomAt(1, (710, 770))
                show sexinserts ayesha belly as bellycum zorder 2 at center, zoomAt(1, (-120, 1100))
                "I have no idea what crazy moves my body pulls off in the next couple of seconds."
                show ayesha cowgirl pose1 -anal
                "But somehow I manage to wriggle my cock out of Ayesha's ass, even with her weight atop me."
                show ayesha cowgirl cumshot ahegao with vpunch
                "She makes a shocked squealing sound as it pops out of her, glancing back over her shoulder as she does so."
                "Even so, my attention is totally absorbed in watching the effect of my cumming a second later."
                show ayesha cowgirl pose3
                show sexinserts ayesha chest cum zorder 1 at center, zoomAt(1, (710, 770))
                with vpunch
                pause 0.2
                show sexinserts ayesha belly cum as bellycum zorder 2 at center, zoomAt(1, (-120, 1100))
                with vpunch
                "The entire load shoots up, striping Ayesha's chest and slowly running down towards her belly."
                "All I can do is pant, desperately trying to catch my breath, as I watch."
                hide sexinserts
                hide bellycum
                $ ayesha.sub += 2
        "Fuck her pussy":
            "All I can think about is the way that Ayesha's body seems to be softening in the moment."
            "Before she was stiff and in need of a massage to loosen up her knotted muscles."
            "But I can already feel that she's loosening up, almost melting at the touch of my hands."
            "And this makes me dwell on the effects my attentions must have had on what lies between her legs..."
            call check_condom_usage (ayesha) from _call_check_condom_usage_117
            if _return == False:
                return "leave_without_gain"
            if CONDOM:
                show ayesha cowgirl condom
            "Before I even have the chance to make a conscious decision, my hands make it for me."
            "Ayesha yelps in surprise as she finds herself being pulled down and onto me."
            show ayesha cowgirl vaginal pose2
            "And then even the sounds that she's making seem to melt, becoming a soft, sensual moan."
            "Which serves as the perfect accompaniment to the sensation that I'm feeling at the same time."
            "Her lips are warm, slick and offer almost no resistance as the head of my cock presses between them."
            "I could almost believe that the inside of her pussy was liquid too, it feels that soft."
            show ayesha cowgirl vaginal pose3
            "And I could imagine pushing on forever, were it not for the sensation of her buttocks as she sits down in my lap."
            ayesha.say "Oh..."
            ayesha.say "Oh, [hero.name]..."
            ayesha.say "That feels SO good!"
            "I'm not about to argue with that statement."
            show ayesha cowgirl vaginal pose2
            "Ayesha's weight is such that the sensation of her above me is incredible."
            "And the inside of her pussy is so soft and slick that it almost takes my breath away."
            show ayesha cowgirl vaginal pose3
            "Even when she begins to ride me, it's almost like there's no resistance whatsoever."
            show ayesha cowgirl pose3 pleasure
            pause 0.35
            show ayesha cowgirl pose2
            pause 0.35
            show ayesha cowgirl pose1
            pause 0.25
            show ayesha cowgirl pose2
            pause 0.25
            show ayesha cowgirl pose3 with vpunch
            "I respond in kind, thrusting into and out of her, trying to keep myself in time."
            show ayesha cowgirl pose3
            pause 0.35
            show ayesha cowgirl pose2
            pause 0.35
            show ayesha cowgirl pose1
            pause 0.25
            show ayesha cowgirl pose2
            pause 0.25
            show ayesha cowgirl pose3 with vpunch
            "Already this is starting to feel like a race, with Ayesha setting the pace and me trying to keep up."
            "But that's not to say that I'm failing to enjoy what she's doing either."
            show ayesha cowgirl pose3
            pause 0.25
            show ayesha cowgirl pose2
            pause 0.25
            show ayesha cowgirl pose1
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose3 with vpunch
            "The need to step up my own efforts and match hers is a striking contrast to the softness of her insides."
            "And I can already feel my heart beating faster with every moment that passes."
            show ayesha cowgirl pose3
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose1
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose3 with vpunch
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose1
            pause 0.15
            show ayesha cowgirl pose2
            pause 0.15
            show ayesha cowgirl pose3 with vpunch
            "But no matter how hard I push myself, the pleasure only becomes ever more intense."
            "So much so that I can't keep from losing it..."
            show ayesha cowgirl vaginal pose3
            call cum_reaction (ayesha, "vaginal", sexperience_min) from _call_cum_reaction_206
            if _return == "vaginal_condom":
                "Ayesha shows no signs of flagging, even as I lose myself inside of her."
                show ayesha cowgirl pose3
                pause 0.25
                show ayesha cowgirl pose2
                pause 0.25
                show ayesha cowgirl pose1
                pause 0.15
                show ayesha cowgirl pose2
                pause 0.15
                show ayesha cowgirl pose3 with vpunch
                "Instead she rides me to the very last, like some magnificent thoroughbred horse."
                show ayesha cowgirl vaginal ahegao with vpunch
                "I watch as she casts her hair this way and that, looking so much like a mane it's almost uncanny."
                with vpunch
                "And it's only when she finally stops moving that I realise the pounding in my ears is my own heartbeat."
            elif _return == "vaginal_outside":
                "Somehow the thought manages to occur to me that now is the time I need to pull out."
                show ayesha cowgirl pose3
                pause 0.25
                show ayesha cowgirl pose2
                pause 0.25
                show ayesha cowgirl pose1
                pause 0.15
                show ayesha cowgirl pose2
                pause 0.15
                show ayesha cowgirl pose3 with vpunch
                "And so, at the very last moment, I almost tear my cock out of Ayesha."
                show sexinserts ayesha chest zorder 1 at center, zoomAt(1, (710, 770))
                show sexinserts ayesha belly as bellycum zorder 2 at center, zoomAt(1, (-120, 1100))
                show ayesha cowgirl -vaginal pose1
                $ ayesha.sub += 1
                "She makes a sudden and surprised sound, which is cut off a second later."
                show ayesha cowgirl cumshot ahegao pose2 with vpunch
                "Then she looks back over her shoulder as I cum straight up her back."
                show ayesha cowgirl pose3
                show sexinserts ayesha chest cum zorder 1 at center, zoomAt(1, (710, 770))
                with vpunch
                pause 0.2
                show sexinserts ayesha belly cum as bellycum zorder 2 at center, zoomAt(1, (-120, 1100))
                with vpunch
                "The entire load shoots up, striping Ayesha's chest and slowly running down towards her belly."
                "All I can do is pant, desperately trying to catch my breath, as I watch."
                hide sexinserts
                hide bellycum
            elif _return == "vaginal_inside_pill":
                ayesha.say "Pill...pill!"
                show ayesha cowgirl pose3
                pause 0.25
                show ayesha cowgirl pose2
                pause 0.25
                show ayesha cowgirl pose1
                pause 0.15
                show ayesha cowgirl pose2
                pause 0.15
                show ayesha cowgirl pose3 with vpunch
                "In the heat of the moment, I almost fail to notice what Ayesha's saying."
                show ayesha cowgirl vaginal creampie ahegao with vpunch
                $ ayesha.love += 1
                "And so I actually shoot my load into her at the same moment her words make sense."
                "I watch in silence as she casts her hair this way and that, riding my orgasm."
                "And it's only when she finally stops moving that I realise the pounding in my ears is my own heartbeat."
            elif _return == "vaginal_inside_pregnant":
                "All I need to see is Ayesha's hand as she traces the line of her rounded belly."
                show ayesha cowgirl vaginal creampie ahegao with vpunch
                $ ayesha.love += 1
                "It's both a reminder of our bond and permission to keep right on going."
                with vpunch
                "She cradles the curve of it as I lose myself inside of her, gasping at my efforts."
                "And I don't think she's ever looked more beautiful than she does right now."
            elif _return == "vaginal_inside_happy":
                with vpunch
                "I feel myself cumming a moment later, filling Ayesha with all that I have to give."
                show ayesha cowgirl vaginal creampie ahegao with vpunch
                $ ayesha.love += 5
                $ ayesha.impregnate()
                "But a moment later I feel dread in the pit of my stomach."
                mike.say "Ayesha - we forgot the condom!"
                "The feeling of dread becomes one of confusion, as she looks back over her shoulder at me."
                "I can't make sense of the fact that she's actually smiling."
                ayesha.say "Mmm..."
                ayesha.say "Don't worry, [hero.name] - it's okay."
                ayesha.say "Everything's okay!"
            elif _return == "vaginal_inside_mad":
                ayesha.say "Ah shit - the condom!"
                with vpunch
                "Ayesha manages to say this at the exact same moment that I lose myself inside of her."
                show ayesha cowgirl vaginal creampie ahegao with vpunch
                $ ayesha.love -= 10
                $ ayesha.sub += 5
                $ ayesha.impregnate()
                "And so what should be the culmination of all that passion and excitement is cut off in an instant."
                mike.say "What the hell?"
                mike.say "How could we forget?!?"
                "But all Ayesha can do is stare at me, as she shakes her head in disbelief."
    return

label ayesha_bdsm_choices:
    scene ayesha bdsm
    if hero.has_skill("shibari"):
        mike.say "Wait, something is missing."
        "I take the ropes from under the bed."
        "And starts tying Ayesha up."
        show ayesha bdsm ropes
        mike.say "There, now we're ready to start."
    menu:
        "Use the paddle":
            "I've chosen a pretty modest-looking leather paddle to get things started."
            show ayesha bdsm mike
            "But all the same, I can see that Ayesha's already intimidated by the sight of it."
            "It's at that precise moment I feel the first thrill of anticipation."
            "Somehow the vulnerability that Ayesha's showing is turning me on."
            "And it's doing so big-time too!"
            "And by now I can really feel my cock straining against the elastic of my shorts!"
            show ayesha bdsm uppaddle
            "Without any warning, I lift up the paddle..."
            "A second later, I hear the crack of leather connecting with skin!"
            play sound spank
            show ayesha bdsm downpaddle at startle(0.05,-10)
            ayesha.say "Ahh..."
            ayesha.say "Mmm..."
            "I wait a moment, keen to give Ayesha the chance to let me know if she's okay."
            "But then she looks back at me over her shoulder, cheeks flushed with colour."
            show ayesha bdsm uppaddle
            "She doesn't say a word, just nods at me."
            "The second blow I land is harder than the first, the crack louder."
            play sound spank
            show ayesha bdsm downpaddle lowerbody at startle(0.05,-10)
            ayesha.say "Oooh..."
            ayesha.say "More..."
            ayesha.say "Please!"
            "I can hear the desperation almost making Ayesha's voice break."
            show ayesha bdsm uppaddle
            "And it makes me all the more keen to give her what she wants."
            "The third time I bring the paddle down on her buttocks, it's much easier."
            "The sound of it cracking against her buttocks doesn't make me wince."
            play sound spank
            show ayesha bdsm downpaddle middlebody at startle(0.05,-10)
            "But even more helpful is the fact that Ayesha yelps, rather than cries out."
            ayesha.say "Ouch..."
            show ayesha bdsm uppaddle pleasure
            ayesha.say "Oh yeah!"
            "The fourth and fifth blows land quicker still."
            play sound spank
            show ayesha bdsm downpaddle with vpunch
            "And before I know it, I've settled into a rhythm."
            "I spank, I hear the crack and then she moans."
            "The mixture of pleasure and pain Ayesha makes is almost addictive."
            show ayesha bdsm uppaddle
            "I honestly don't know if it's her sturdy build that makes her soak up the punishment so well."
            "Or whether she's just starting to get an appetite for this kind of thing."
            "But either way, she's not asking me to stop!"
            "This means that I need to keep a tighter watch on just what I'm doing to her."
            play sound spank
            show ayesha bdsm downpaddle upperbody with vpunch
            "And when I start to think I see the threat of bruises on her skin, I slow everything down."
            show ayesha bdsm normal availablepaddle
            "I can hear the disappointment in Ayesha's cries as I wind things up."
            "But I want to stop now, while she can still bear to sit down afterwards!"
            $ ayesha.flags.paddle_used = True
        "Use the whip" if ayesha.flags.paddle_used:
            "I think that we've graduated beyond the simple leather paddle I used the last time we did this."
            "And so I've bought an actual whip to level-up the experience for the both of us."
            "I say whip, but it's more like a riding crop."
            show ayesha bdsm mike
            "The thongs that dangle from the handle are tied in small knots at the end."
            "I'm trying to downplay the thing to myself this whole time."
            "But I see Ayesha's eyes go wide at the sight of it."
            mike.say "Come over here, Ayesha."
            mike.say "Don't make me come over there and fetch you!"
            "Somehow the authority in my voice makes Ayesha snap out of it."
            "She nods and then hastily hurries over to do as she's told."
            "Ayesha obediently strips and lie on the bed, thrusting her ass towards me."
            "Her buttocks are so smooth and firm."
            "And I can see no lingering signs of the last spanking I gave her either."
            "Aware of the fact that she's nervous of the whip, I don't waste any time."
            show ayesha bdsm upwhip
            "I just swing the thing and get down to business."
            "But even I'm not prepared for the volume of the crack it makes."
            play sound spank
            show ayesha bdsm downwhip at startle(0.05,-10)
            ayesha.say "Argh..."
            ayesha.say "Oooh...ow!"
            "I almost end up holding my breath after that."
            "I'm waiting for Ayesha to call the whole thing off."
            "But much to my surprise, she simply nods her head for me to continue."
            show ayesha bdsm upwhip
            "And so I take a deep breath and swing the whip for a second time."
            ayesha.say "Hmmm..."
            play sound spank
            show ayesha bdsm downwhip at startle(0.05,-10)
            ayesha.say "Mmmm..."
            ayesha.say "Oh yeah..."
            show ayesha bdsm pleasure
            ayesha.say "More please!"
            show ayesha bdsm upwhip
            "Given permission to keep going, I force myself to quicken my pace."
            "Soon enough, Ayesha is quivering and yelping in anticipation of each blow."
            play sound spank
            show ayesha bdsm downwhip lowerbody at startle(0.05,-10)
            "And the only thing more of a turn-on than that is what she does after it's fallen across her buttocks!"
            "The sound of satisfaction that she makes afterwards is more than memorable."
            "In fact, I'd go as far as saying it's one of the sexiest things I've ever heard!"
            show ayesha bdsm upwhip
            "It's like a low rumble, almost a lowing or a growl."
            "Even alone it's enough to let me know that Ayesha's enjoying herself."
            play sound spank
            show ayesha bdsm downwhip middlebody with vpunch
            "And that she wants more too!"
            "I oblige her as best I can, raining down blows on her buttocks as fast as I dare."
            show ayesha bdsm upwhip
            "Before too long, Ayesha's panting in what sounds like desperation."
            "And I can feel my heart pounding inside of my own chest too."
            play sound spank
            show ayesha bdsm downwhip upperbody with vpunch
            "Sensing this means we're getting a little too carried away, I begin to slow down."
            "As I do so, I hear the sound of Ayesha's pants becoming less pronounced with each second that passes."
            show ayesha bdsm availablewhip
            $ ayesha.flags.whip_used = True
        "Use the nipple clamps" if ayesha.flags.whip_used:
            "The nipple clamps are deceptively small things to look at."
            "They're made of metal with rubber sheaths attached to the points of contact."
            "And a metal chain links the pair together, long enough reach between a pair of breasts."
            "I can't help swinging them around my finger as I follow Ayesha to the bed."
            show ayesha bdsm mike
            "Ayesha eyes the clamps as I stand over her."
            "But a quick glance down at her nipples shows me that they are stiff as hell right now."
            "And I can instantly feel my cock starting to echo the sentiment at the sight of it."
            "I don't know if she's scared or turned-on - maybe a little of both!"
            mike.say "I'd say this won't hurt a bit."
            mike.say "But we both know that'd be a lie."
            mike.say "And it is kind of the point too!"
            "Ayesha nods, biting her lip in anticipation of what's to come."
            "I sit down on the bed beside her, leaning over her naked form."
            "With the first clamp in one hand, I pinch it open and lower it towards her exposed nipple."
            "Ayesha begins to quiver visibly, which makes her breasts shudder in turn."
            "And by the time I have the clamp hovering over her nipple, she's almost gasping for breath too."
            "It's then that I close the clamp, so close to the tip that she must feel it."
            show ayesha bdsm clamps
            "But I make sure that her nipple is not actually caught in the clamp at all."
            "Ayesha gasps desperately, convinced for a moment that it's biting down on her."
            "Then her eyes dart down to watch me stroking the nipple with the closed clamp."
            "I don't know if it's that I'm playing with her nipples that's making her moan."
            "Or whether she's getting off on the fact that I'm teasing her at the same time."
            "Either way, Ayesha's becoming more turned on with each second that passes."
            "So much so that when I actually let the first one clamp on her nipple, she almost doesn't notice!"
            ayesha.say "Ah..."
            show ayesha bdsm clamps pleasure
            ayesha.say "Oh...oh god!"
            mike.say "How does that feel, Ayesha?"
            mike.say "Does it feel good?"
            ayesha.say "Y...yeah..."
            ayesha.say "Oh go...yeah..."
            mike.say "You want more?"
            "Ayesha nods her head desperately, biting her lip again."
            show ayesha bdsm clamps normal
            "I give her what she wants, letting the second clamp bite down on her other nipple."
            "She lets out a groan of pleasure and pain."
            "The two sounds so intermingled that one can't be told from the other."
            "Sitting back to watch, I find Ayesha's eyes fixed on mine."
            "She's almost panting now."
            "Her hands are caressing her body the whole time, as if looking for a means of release."
            "But every time they stray close to her nipples, I see Ayesha battling against herself."
            show ayesha bdsm clamps pleasure
            "The natural thing to do would be to pull the clamps off, but she won't do that."
            "So instead she writhes in exquisite agony on the bed."
            "I want to help, though I'm not about to release her myself either."
            "But maybe I can speed things along a little."
            "Taking hold of the chain hanging between Ayesha's breasts, I give it a short, sharp tug."
            "The effect is instant, making her yelp in pain."
            "But I also see Ayesha's hands flit towards her groin as well."
            "I give the chain another tug, harder this time."
            "Now Ayesha can't keep her hands away from her pussy, rubbing at the lips in sheer frustration."
            "More tugs see her begin to play with herself almost frantically, as if doing so will free her."
            "I can hear myself panting and moaning at the mere sight of what Ayesha's compelled to do to herself."
            "And as she starts to moan in anticipation of the inevitable orgasm, I feel almost dizzy with arousal."
            show ayesha bdsm clamps ahegao squirt
            "With one final jerk of my hand, I tug the clamps clean off of Ayesha's nipples."
            "The shock pushes her over the edge, and she buries her head in the pillows as she cums violently."
            $ ayesha.flags.nipple_clamps_used = True
        "Use electrodes" if ayesha.flags.nipple_clamps_used:
            "I can understand the look of surprise that appears on Ayesha's face."
            show ayesha bdsm mike
            "After all, I am holding a full hand of patches and wires!"
            "It's actually called an electrastim, a sex toy that delivers a small electric shock."
            "Ayesha eyes the wires as I stand over her."
            ayesha.say "Wha...what are these things?"
            mike.say "Electrodes, Ayesha."
            mike.say "They deliver a small electric shock."
            "This revelation makes Ayesha stare at me in amazement."
            ayesha.say "You're going to shock me?!?"
            mike.say "Not like with a taser, Ayesha."
            mike.say "Trust me, it's more like a tingling sensation."
            mike.say "Painful, sure - but fun painful!"
            "Ayesha nods, but still doesn't look totally convinced."
            "I sit down beside her on the bed and reach for the tub on the table nearby."
            "It contains a special lube that's electroconductive, made specially for this kind of play."
            "Ayesha watches me intently as I begin to rub it around her body, taking extra time around her pussy."
            show ayesha bdsm mike finger
            "Out of the corner of my eye, I can see her nipples stiffening at my touch."
            "But I've done my homework on this one, and I know it's below the waist only."
            "I can't put an electrode anywhere near Ayesha's heart."
            "So that means those exquisite nipples are going to miss out on what's to come."
            ayesha.say "Mmm..."
            ayesha.say "[hero.name]..."
            ayesha.say "Your fingers feel so good down there!"
            ayesha.say "Do you really have to use that thing..."
            "By way of an answer, I apply the electrodes on strategic places on Ayesha."
            show ayesha bdsm mike useelectrodes
            "I set up the device on minimum intensity."
            "And without any warning, I start the training."
            ayesha.say "Oh..."
            show ayesha bdsm mike startelectrodes
            ayesha.say "Oh god..."
            "Even when I turn it off, I can still hear her panting in shock."
            "I look her straight in the eye, cocking my head to one side."
            mike.say "How was that, Ayesha?"
            mike.say "You want more?"
            "Ayesha doesn't utter as much as a single word in response."
            "But she nods her head with what almost looks like desperation."
            "I increase a little the intensity and push the start button."
            "She arches her back almost the same second my finger reaches the button."
            show ayesha bdsm mike startelectrodes
            "And she sucks in her breath, again panting at the sensation."
            "The difference is that this time I don't allow her the mercy of stopping."
            "Instead, I slowly increase the device settings."
            "Ayesha is almost moaning by now, not able to form actual words."
            show ayesha bdsm mike startelectrodes pleasure
            "The sound is part pleasure and part plea, asking for more."
            "And then the electric stimulation hits, and she begins to writhe on the bed."
            "Where before she was twitching and wriggling, now she's flopping like a fish out of water."
            "And as she starts to moan in anticipation of the inevitable orgasm, I feel almost dizzy with arousal."
            "I suddenly switch the device to its maximum capacity."
            show ayesha bdsm mike startelectrodes ahegao squirt
            "The shock pushes her over the edge, and she buries her head in the pillows as she cums violently."
    hide ayesha bdsm
    $ ayesha.sub += 2
    $ ayesha.flags.bdsm_training += 1
    return

label ayesha_fuck_date_handjob:
    "As I feel her reach down with one hand and begin to stroke my groin."
    "The sensation makes me gasp, filling me with the desire for more of the same."
    "So much so that I can't help breaking off the kiss and gasping for air."
    ayesha.say "Hmm..."
    show ayesha happy
    ayesha.say "You like that, huh?"
    ayesha.say "You want me to play with you some more?"
    "I nod desperately."
    mike.say "Yeah, Ayesha..."
    mike.say "I want that..."
    mike.say "Touch me that way and I'll end up cumming in my pants!"
    "Ayesha lets out a laugh of pure and genuine delight."
    "But she shakes her head at the same time."
    ayesha.say "Aww..."
    ayesha.say "I'm sure we can do better than that!"
    "Keeping one hand on my groin, Ayesha uses the other to take one of mine."
    "Then she leads me across the floor to the side of my bed."
    "I offer no resistance as she pushes me down, sitting on the mattress."
    show ayesha handjob with fade
    "She follows me down too, until she's kneeling on the floor in front of me."
    "Ayesha then takes the time to strip off her clothes, letting me watch her every move."
    "Next she unzips my flies and pulls down my pants, exposing my cock for the first time."
    "No surprise that it pops straight up, standing to attention before her."
    ayesha.say "Now that's what I'm talking about!"
    ayesha.say "Let me get my hands on that thing..."
    show ayesha handjob mid
    pause 0.35
    show ayesha handjob up
    pause 0.35
    show ayesha handjob mid
    pause 0.35
    show ayesha handjob down
    "Ayesha reaches out to take hold of my cock a moment later."
    "And for a brief second I'm reminded of just how powerful her hands actually are."
    "That and all the pain I've seen them inflict while she was in a wrestling ring."
    "Despite the fact that I trust Ayesha, I can't help holding my breath."
    "But as she finally has me in her hands, I soon feel foolish for doing so."
    "You see the thing that I forgot is just how hard it is to do what Ayesha does."
    "How much dexterity it takes to pull off without harming anyone."
    "What was I actually expecting her to do?"
    "Grab hold of my cock and twist it into the shape of a balloon animal?"
    "Instead I find Ayesha's touch is firm and yet gentle."
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob down
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob down
    "Her hands move with purpose and precision."
    "And I'm sure that she knows exactly what she's doing too."
    "One of her hands cups my balls, holding them in the palm."
    "At the same time the other grasps the base of the shaft."
    "The latter hand begins to move upwards, index-finger and thumb forming a ring."
    "The other three fingers trail behind, stroking as they go."
    "It's not until this hand reaches the head and begins to descend that the other moves."
    "But when it does, it's to squeeze my balls, which makes me gasp with surprise."
    "Though not with enough pain to make me wince."
    "Just enough to add spice to the sensation."
    "I manage to bite my lip and keep from crying out."
    "This means that Ayesha's not distracted and keeps right on going."
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.15
    show ayesha handjob mid
    pause 0.15
    show ayesha handjob down
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.15
    show ayesha handjob mid
    pause 0.15
    show ayesha handjob down
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.15
    show ayesha handjob mid
    pause 0.15
    show ayesha handjob down
    "Her first hand is picking up speed by now, moving up and down."
    "She tightens her grip at what feels like just the right points."
    "Somehow she seems to know instinctively when to do it."
    "When precisely will be sure to send a jolt of pleasure through me."
    "I almost jump as I feel each of those surges."
    "And more than once I'm sure that she's going to make me cum."
    "But somehow I hold on in there for a little longer."
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob down
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob down
    "I don't know if that's on account of my own willpower."
    "Or else Ayesha's able to prevent it from happening before she's ready."
    "Either way, I can feel my heart pounding in my chest."
    "And the sensation of blood rushing in my ears."
    "Now this next part doesn't really make any sense."
    "And you might think that it makes me sound crazy."
    "But I swear that what pushes me over the edge isn't the touch of Ayesha's hand."
    "I might be too confused from all the pleasure I'm feeling to know for sure."
    "Yet it's the moment that she actually raises her head and looks me in the eye."
    "That's when I'm sure I can't hold on any longer."
    "Ayesha's face is so beautiful, so full of passion and desire."
    "I feel like I'm being pushed over the edge of a towering cliff!"
    mike.say "Ayesha..."
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob down
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob down
    mike.say "I...I..."
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob up
    pause 0.3
    show ayesha handjob mid
    pause 0.3
    show ayesha handjob down at startle(0.05,-10)
    ayesha.say "Oh, don't worry..."
    ayesha.say "I know!"
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob up
    pause 0.25
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob down at startle(0.05,-10)
    pause 0.25
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob up
    pause 0.25
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob down at startle(0.05,-10)
    "Ayesha stares up at me serenely as it happens."
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob up
    pause 0.25
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob down at startle(0.05,-10)
    pause 0.25
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob up
    pause 0.25
    show ayesha handjob mid
    pause 0.25
    show ayesha handjob down at startle(0.05,-10)
    "And what follows seems to play out in slow-motion."
    show ayesha handjob mid
    pause 0.2
    show ayesha handjob up
    pause 0.2
    show ayesha handjob mid
    pause 0.2
    show ayesha handjob down at startle(0.05,-10)
    pause 0.2
    show ayesha handjob mid
    pause 0.2
    show ayesha handjob up cum with vpunch
    "She never moves a muscle as I shoot my load."
    show ayesha handjob mid -cum
    pause 0.2
    show ayesha handjob up
    pause 0.2
    show ayesha handjob mid
    pause 0.2
    show ayesha handjob down cum with vpunch
    pause 0.2
    show ayesha handjob mid
    pause 0.2
    show ayesha handjob up -cum
    pause 0.2
    show ayesha handjob mid
    pause 0.2
    show ayesha handjob down cum with vpunch
    "And from where she's kneeling, Ayesha takes it square in the face."
    show ayesha handjob mid -cum
    pause 0.2
    show ayesha handjob up
    pause 0.2
    show ayesha handjob mid
    pause 0.2
    show ayesha handjob down cum with vpunch
    "Lines of sticky, white cum spatter her face."
    show ayesha handjob mid -cum
    pause 0.3
    show ayesha handjob down
    "They stand out stark against her perfect ebony skin."
    "Nose, cheeks, lips and chin are all covered as I watch."
    "Then gravity takes over and it begins to move slowly downwards."
    "Ayesha chuckles as she licks her lips, swallowing all that she can."
    ayesha.say "Mmm..."
    ayesha.say "I hope you enjoyed that as much as I did."
    "There's no hope of me being able to answer that."
    "In fact I hardly manage to nod my head before I fall backwards."
    "Flopping onto the mattress, I can only lie back and wait."
    "Hoping that my heart will eventually stop beating like a hammer."
    return
return

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
