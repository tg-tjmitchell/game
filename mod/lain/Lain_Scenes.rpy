# init 969 python:
#    config.label_overrides["sleep"] = "sleep_m"

label sleep_m_lain:
    $ renpy.end_replay()

    python:
        if not game.get_flag_value("female"):
            game.room = "bedroom1"
        else:
            game.room = "bedroom4"
        duration = 8
        if game.hour + duration > 23:
            wake_up = game.hour + duration - 24
        else:
            wake_up = game.hour + duration
        alarm = False
        if game.get_flag_value("alarm_clock"):
            alarm_time = game.get_flag_value("alarm_time")
            if wake_up > game.hour and wake_up > alarm_time:
                alarm = True
            elif wake_up < game.hour and (wake_up > alarm_time or game.hour < alarm_time):
                alarm = True
        if alarm:
            if game.hour > alarm_time:
                duration = 24 - game.hour + alarm_time
            else:
                duration =  alarm_time - game.hour
        if duration > hero.hunger()*2:
            duration = hero.hunger()*2
    if not duration > 0:
        "I am not tired."
        return
    scene bg black with dissolve
    python:
        energy_recovery = duration
        if duration >= 8:
            energy_recovery += 1
            hero.fun += 1
            if hero.has_skill("no_sleep"):
                duration -= 1
                energy_recovery += 1
            if "luxury bed" in hero.inventory.keys():
                duration -= 1
                energy_recovery += 1
        if duration < 1:
            duration = 1
        hero.energy += energy_recovery
        hero.hunger -= duration/2
        hero.grooming -= duration/3
        if duration >= 4:
            if "fitness machine" in hero.inventory.keys():
                if randint(1,3) == 3:
                    hero.fitness += 1
            if "knowledge machine" in hero.inventory.keys():
                if randint(1,3) == 3:
                    hero.knowledge += 1
            if "charm machine" in hero.inventory.keys():
                if randint(1,3) == 3:
                    hero.charm += 1
    $ game.pass_time(duration)
    pause 1.0
    scene expression "bg "+game.room
    with dissolve
    if alarm:
        $ renpy.sound.play("sd/alarm_clock.mp3")
    return

label gal_aletta_event_03b:
    call gallery_anonymous50000_setup_hero
    call gal_setup_aletta
    $ game.room = "street"
    scene bg street
    show aletta suit hairdown
    aletta.say "Say...would you like a ride home?"
    aletta.say "You'd be on your doorstep before you knew it."
    aletta.say "Especially with the way I ride!"
    "Right now, I can believe her!"
    mike.say "Sure, Aletta - I'd love to hitch a ride home with you!"
    "My almost too eager response elicits a sly, knowing smile from Aletta."
    "I'm sure she's fully aware of just how much she's managed to reel me in with all of this biker chick stuff."
    "There might be a very real sexual undertone to what's going on here."
    "But Aletta offered me the chance to ride her bike - not to ride her."
    aletta.say "Just keep your feet up and make sure you hold onto me...tight."
    mike.say "Okay, okay...please don't go so fast that I fall off!"
    aletta.say "No promises, [mike.name] - so like I said, hold onto me real tight!"
    hide aletta
    show aletta ride mike
    "Aletta says all of this even as she's revving the bike and pulling away from the kerb."
    "I'm sure she's doing this on purpose, filling my head with the need to cling onto her and then adding acceleration as a motivator."
    "I've seen people doubled up on bikes many times in the past, and I try to copy their example."
    "But I still have to deal with the fact that I'm basically clinging onto Aletta for what feels like dear life."
    "Don't get me wrong - it's not that I don't WANT to cling onto Aletta under the right circumstances."
    "Though I fear that I'm going to end up paralysed and hanging off of her back like a priapic Yoda, still stuck in place even after the ride is over and done with."
    "I have my hands somewhere at the top of Aletta's thighs, trying to hold on well enough not to fall into traffic and yet not tight enough to make her think I'm already taking liberties."
    "She begins to speed up as soon as the first opportunity presents itself, weaving in and out of traffic with, what seems to me at least, increasing abandon."
    "So I have no choice other than to accept that my life is literally in her hands."
    "I try to distract myself by focussing on the sensations of being this close to Aletta."
    "I know I was going on about keeping this platonic and not getting sexual before now."
    "But I really need the distraction, and so let myself off the hook on this occasion."
    "What can I say about it that you've not already imagined?"
    "Aletta's body is pretty damn impressive through the clothes she wears to work."
    "But through supple leather, it's simply divine."
    "Her back an buttocks are quite possibly the most comfortable thing I've ever felt against my chest."
    "Not to mention lower down..."
    show aletta ride mike lboob
    "Before I realise what I'm doing, my hands are no longer just holding onto Aletta's thighs for fear of falling off."
    "I can't help moving them up and down, almost massaging her through the leathers as I do so."
    "The need to keep up my grip means that I'm not being in the least bit gentle, but rather kneading handfuls of her beneath the leggings of her bodysuit."
    "Aletta must be well aware of what I'm doing, but she makes no attempt to slap away my hands or pull the bike over."
    "Instead, I swear she actually begins to rev the bike's engine almost in time to my squeezing of her thighs."
    "She also starts to go faster and ride with more abandon than before."
    "Though now, where before this would have intimidated me, I can't help finding that the arousing element of the ride turns the speed into something I actually enjoy."
    "The thought that Aletta is piling on the speed in direct response to my massaging her thighs is an incredible turn-on."
    "It feels almost as though she and the bike are linked, as though they're one entity."
    show aletta ride mike lboob pussy
    "The more I stir Aletta, the more the bike revs its engine and builds its speed."
    "My head is suddenly full of crazy thoughts, like making love to her while we're in motion, or mounting her as if she were a bike herself."
    "Suddenly I wonder if she can feel my dick through those leathers?"
    show aletta ride mike lboob pussy happy
    "I can't exactly help having a raging erection right now, can I?"
    "I'm genuinely worried about cuming in my pants if this keeps up as well!"
    "But then I can feel the speed of the bike lessening."
    "I shake off the almost trance-like state into which I'd fallen on the back of the bike and look around me."
    hide aletta
    show aletta suit happy
    "We're pulling up at the end of my street, just a couple of metres from my front door."
    "I step off of the bike, almost shaking from the adrenaline still coursing through my veins."
    "Aletta flips up the visor of her helmet as I hand mine back to her."
    mike.say "Th..Thanks...Thanks for the lift...Aletta."
    "She smiles, and it's then that I know she can't have been ignorant of what even such a short ride with her has done to me."
    aletta.say "No problem, [mike.name] - it was my pleasure."
    mike.say "Well, I guess I'll see you at work tomorrow, yeah?"
    "Aletta nods and gives me a little wave."
    aletta.say "This was fun...we'll have to do it again some time, maybe?"
    "I nod, trying not to look either nervous or too turned on at the prospect."
    aletta.say "Yeah, I'd really love to let you have ride with me sometime soon..."
    "It's only when she's driven away from the kerb and I actually think about what she actually said, that I realise she never as much as mentioned the bike in relation to the proposed 'ride'."
    $ renpy.end_replay()

label gal_aletta_event_04:
    call gallery_anonymous50000_setup_hero
    call gal_setup_aletta
    $ game.room = "alettaoffice"
    scene bg alettaoffice
    show aletta
    "I hear Aletta huff in aggregation and reach down to take her heels off all of a sudden."
    "We were working over again and she had seemed in a cranky mood the whole time."
    aletta.say "I hate that I have to wear these stupid high heels everyday."
    mike.say "Why don’t you just wear flats then?"
    aletta.say "Can’t, part of the dress code for us bosses. Makes us look more professional or some bullshit like that. All it does is give me sore feet!"
    "She starts rubbing her foot with the cutest pout I have ever seen her have."
    "I give her a smirk."
    mike.say "Here, let me help you with that."
    "I reach down and lift her legs up and put her feet in my lap."
    "She raises her eyebrow at me and moves so I can’t see her underwear to my disappointment."
    aletta.say "What are you doing, [mike.name]?"
    mike.say "Helping."
    "With that I start massaging her right foot and she makes a sound of pleasure."
    aletta.say "I might have to make you do this more often."
    "She leans into the back of the couch and puts her other foot in my lap close to my crotch, teasingly close."
    "I start to notice that ever time I find a good spot while massaging her foot she gets a little bit closer to my crotch her other one."
    "When I switch to her other foot she presses the first one completely against my groin and I have to hold back a moan."
    "She keeps pressing harder and rubbing with her foot as I massage all the while making complete eye contact with me."
    "For some reason I find this so hot."
    menu:
        "Talk dirty to her":
            mike.say "Well, well, aren’t you a naughty girl?"
            show aletta blush
            "She gives me a smirk."
            aletta.say "Me? The naughty one? You are the one getting hard by your boss rubbing you off. Looks like you are the bad one."
            mike.say "Me? You started it."
            aletta.say "No, I believe you did when you tried to look up my skirt."
            "I can’t really deny this."
            "She gives me a wink."
        "Pretend not to notice what she is doing":
            "I try my hardest for as long as I can to pretend like I can’t feel what she is doing."
            "But it just feels so good, even if it is just through my pants."
            "Finally a moan escapes me despite myself."
    show aletta happy
    "Aletta laughs and get up off the couch."
    "She gives me a sexy look as she lifts up her skirt just enough to hook her thumbs into her panties and pull them down her legs while making eye contact."
    "I can feel my heart pounding and my cock throbbing as she does so."
    "I can’t take my eyes off of her."
    show aletta oral noman
    "With a laugh she tosses them onto the floor and then places her hands on the table next to the couch."
    "Her pussy is just barely covered by the bottom of her skirt and she looks back at me with a lustful look as if temping me."
    "She spreads her legs more as if in invitation."
    menu:
        "Push her skirt up gently":
            "Getting up slowly I rub her bottom before taking the hem of her skirt in my hands and pushing it above her ass."
            "I look at what was before me and it is such a beautiful sight."
            "Her lips are already wet for me."
        "Be rough with her":
            "I yank her skirt up over her ass and give the right side a hard slap making her gasp."
            "She looks back at me in shock but pushes back against me as if she wants more."
            "So I give her another real quick slap before moving on to more fun."
    show aletta oral manb
    "I take my fingers and run them along her lips slowly and teasingly until I suddenly thrust them into her center and she lets out a moan, pushing back to further fill herself with them."
    "Only a few minutes of this and her juices are already all over my fingers and threaten to run down her legs."
    "Needing more leverage, she drops down to her knees on the table."
    "It is the sexiest sight I have ever seen."
    "I follow suit, going down to my knees on the floor so my face is level with her pussy."
    "I love the smell of her and have a feeling I am going to enjoy the taste of her as well."
    show aletta oral mana tongue
    "I plunge my tongue inside and she lets out a startled but pleasured yell."
    aletta.say "Oh [mike.name]..."
    "Her moan is so sexy I decide to reward her by rubbing her clit in slow circles and continue to lick her out at the same time."
    "I hear her start to pant heavily."
    aletta.say "[mike.name]... [mike.name]... I’m... I’m going to..."
    mike.say "It’s okay Aletta, just let go and enjoy yourself."
    "I quickly replace my tongue with my fingers to help her along and she lets out a long drawn out moan as she squirts on my face."
    menu:
        "Try to catch it in your mouth":
            hide aletta
            show aletta oral mana cum
            "Knowing she was about to do so I had opened my mouth trying to catch as much as I could, licking my lips when she was done."
            mike.say "Mmm, Aletta you taste so good."
        "Quickly shut your mouth":
            hide aletta
            show aletta oral manb cum
            "Knowing she was about to do that, I quickly try to shut my mouth but didn’t turn my head quick enough."
            "I make a face but try not to let her see it."
    hide aletta
    show aletta oral mana arm
    "I start to suck on her clit while still thrusting my fingers back and forth in her and she moves to give me more access as more needed, breathy, moans come out of her mouth."
    show aletta oral mana arm tongue
    "I lick her from her clit to her taint and back again as she tries to push back on my face."
    "She squirts again and seems to be losing control of herself."
    "I massage the walls of her vagina and nurse her clit at the same time and don’t let up as I hear her beside herself in pleasure."
    "She tries to say my name but can hardly speak."
    show aletta oral mana arm tongue orgasm
    aletta.say "[mike.name]!"
    "I suddenly feel a shudder go through her and she lays her head down on her arms as she rides out the rest of her orgasm."
    "Standing up I use a tissue to wipe off my face before stealing her panties and pocketing them."
    "I didn’t think she was going to miss them."
    $ renpy.end_replay()

label gal_aletta_event_05b:
    call gallery_anonymous50000_setup_hero
    call gal_setup_aletta
    show aletta shooting mike forest
    "Breathe, just breathe and keep calm!"
    "I've shot a gun before, and this is no different to those times."
    aletta.say "You okay?"
    mike.say "Sure, sure...I'm fine."
    mike.say "It's just...new gun, you know?"
    aletta.say "Okay...but there was just one more thing."
    aletta.say "I'd thought of it as a forfeit, to make it a little harder for you to shoot straight."
    aletta.say "But if you're nervous, then maybe it'll actually help to calm you..."
    "With that enigmatic last line, she kneels down slowly in front of me."
    "And then she starts to unzip my pants, while she smiles up at me slyly."
    "Bloody hell - she's really going to give me a blow-job while I'm supposed to be shooting this thing!"
    menu:
        "Are you skilled at shooting guns?"
        "Yes":
            "It's weird, but there's just something empowering about the thought of Aletta giving me oral while I'm shooting a big, macho handgun."
            "Maybe it's tapping into the primitive parts of my brain, but I suddenly feel incredibly aroused by what's going on."
            "The biggest side effect of this is that, by the time Aletta gets my dick out of my pants, I'm already almost fully erect."
            "She smiles at the sight of it, chuckling to herself."
            show aletta shooting mike forest bj lick
            "It doesn't take long for Aletta to have me standing fully to attention, as she strokes and caresses the shaft."
            "I take aim for the first can almost the same moment that she begins to lick tentatively at the tip of my dick."
            show aletta shooting mike forest bj suck
            "Her lips close around the head as I squeeze the trigger."
            show aletta shooting mike forest bj suck fire
            "In the confusion of the resulting crack of gunfire, Aletta takes me deeper into her mouth."
            "Bullseye - the first can is nowhere to be seen, blown clean off of the wall."
            hide aletta
            show aletta shooting mike forest bj suck
            "Aletta's pace quickens now, and I can feel the sensation of her full lips travelling up and down, her tongue working away at me."
            show aletta shooting mike forest bj suck fire
            "The second shot comes as if carried on this feeling, as easy as me simply walking up and pushing it over with a finger."
            hide aletta
            show aletta shooting mike forest bj suck
            "Two cans down, one to go."
            "Aletta's working on me like a machine by now, her head bobbing back and forth."
            "I look down at her for a moment, and I almost forget about taking my last shot."
            "She has her eyes closed and an almost peaceful look in them."
            "The sunlight is coming down, dappled by the leaves and branches overhead."
            "She looks amazing, mottled in the shadows and shade."
            "I feel like I could lose myself, right here and now, just looking at her."
            "But I resolve to take a shot at my last can before she makes me cum."
            "I have the shot all lined up just as I realise how close she's actually brought me."
            "Trying to breathe evenly, I begin to squeeze the trigger for one last shot."
            hide aletta
            show aletta shooting mike forest bj lick fire
            "And almost at the same moment that the gun fires, Aletta sends me over the edge."
            show aletta shooting mike forest bj lick fire facial
            "As I cum, the gun is thrown around in my hand, and it's all I can do to keep from firing off the remaining bullets in the clip."
            "Aletta makes sure that she finishes the job neatly, licking me clean afterwards."
            "When she's done, I risk a glance at the wall."
            "Three shots and three hits."
            "I wonder if that's more to do with my skills or Aletta's."
        "No":
            "Aletta doesn't find me very aroused when she first pulls my dick out."
            "But under the circumstances, can you blame me?!?"
            "Not that it discourages her to any great degree though."
            show aletta shooting mike forest bj lick
            "I try to tear my eyes away as she begins to stroke the shaft of my dick with her fingers, occasionally bringing it to her lips and kissing the tip."
            "I look down the barrel of the gun, amazed to see just how much it's shaking."
            "The one thing that I know for sure is that I'm not exactly shrinking from the situation - if you understand what I mean?"
            "Maybe it's the danger of doing something this risque and dangerous out in the open like this."
            "Maybe I'm having a perverse burst of excitement from handling a powerful gun in such a reckless manner."
            "Or just maybe Aletta's that damn good with her fingers and lips that I can't help stirring at her attentions."
            "She certainly looks good as I risk a glance down at her."
            "I'm semi-erect by now, and well on my way to being fully standing to attention."
            show aletta shooting mike forest bj suck
            "Aletta looks up at me as she slips her lips around my cock."
            "Her big, blue eyes are full of mischief and her lipstick glistens in the afternoon sunlight."
            show aletta shooting mike forest bj suck fire
            "Without thinking, I squeeze the trigger, sending a shot flying crazily wide of the mark."
            "While I jerk at the deafening sound, somehow Aletta manages to remain still."
            hide aletta
            show aletta shooting mike forest bj suck
            "Even the exaggerated motion of my dick she takes completely in her stride, widening her eyes in mock surprise as I push deeper into her open mouth."
            "From there, it's almost impossible for me to pay more attention to shooting straight than to what Aletta's doing to me."
            "Call me a pussy for not being able to concentrate on the gun if you like."
            "But I'm not ashamed to say that I was far more interested in the sensational things that I discovered Aletta could pull off with her tongue that afternoon."
            "I can't recall just how many bullets there were in the magazine."
            show aletta shooting mike forest bj suck fire
            "Only that I most of them randomly into the woods, completely missing the targets."
            "I might have grazed one of Aletta's cans, and I know I fired at least one shot almost straight up into the air."
            "Part of me expected that one to hit a passing bird, just to add to the insanity of what was happening to me right there and then."
            hide aletta
            show aletta shooting mike forest bj suck mouth
            "About the only thing that I did manage to shoot on target, was when I finally came into Aletta's mouth."
            "She smiled as she released me and swallowed without pause of hesitation, knowing full well what she had managed to make me do."
    hide aletta
    show aletta suit
    "Aletta looks over my shoulder at the wall, smiling like a cat at the evidence of my performance."
    "She seems inordinately pleased with the effect her attentions seemed to have upon me."
    aletta.say "My turn!"
    "She takes the gun from me and replaces the clip, ensuring that she has a full load."
    show aletta shooting forest
    "And then she takes up a firing stance, looking at me with raised eyebrows."
    "It's then that I realise she's waiting for something."
    "Specifically, she's waiting to see if I'll reciprocate while she's shooting!"
    "Well, fair's fair, I suppose!"
    "And really, is it that much of a chore to play with a girl the likes of Aletta?"
    "There are guys that'd kill for the chance to do just that!"
    "I nod eagerly, walking round behind her and open her flies."
    show aletta shooting forest finger open
    "In a moment, I have her suit open and pull them halfway down her thighs."
    "For all of her outward confidence, I can already feel her pussy almost quivering at my touch."
    show aletta shooting forest finger open fire
    "I probe the length of her pussy with one finger, and then hear the crack of the gun firing."
    hide aletta
    show aletta shooting forest finger open
    "A glance over her shoulder reveals that Aletta never even turned her head as she pulled the trigger, sending the shot way off target."
    "Realising what she's done, she shakes her head and tries to concentrate on the task at hand."
    "And now I see that I have a challenge too!"
    hide aletta
    show aletta shooting forest finger open juice
    "Using my fingers to stroke lower between Aletta's lips, I slip my free hand under her top and begin to massage her breasts."
    show aletta shooting forest finger open fire
    "She actually moans a little at that, but then steels herself and fires off a shot that I hear connect."
    hide aletta
    show aletta shooting forest finger open
    "My only answer is to take hold of one of her nipples and pinch it, beginning to push my fingers in deeper still into her pussy."
    show aletta shooting forest finger open juice fire
    "Aletta tries to get off another shot before the effects take hold."
    hide aletta
    show aletta shooting forest finger open juice cum
    "But all too soon she's almost crying at what I'm doing to her pussy and breasts."
    "The fingers playing with her breasts are slick from her sweat, and those in her clit are already wrinkling from how wet she's become."
    show aletta shooting forest finger open juice cum fire
    "I almost forget the sound of the shots that she's firing, not really caring any longer who wins the shooting contest."
    show aletta shooting forest finger open juice cum
    "In the end, I vaguely hear the sound of Aletta dropping the gun onto the ground, before clasping her hands around my neck."
    show aletta shooting forest finger open juice cumhard
    "I still have my fingers deep in her pussy when she finally cums, and I feel every twitch and flex of her muscles as she does so."
    "Afterwards, I see one can missing, one on its side and another completely untouched."
    "A result of which I feel I can be quite proud."
    hide aletta
    show aletta suit
    "Aletta packs the gun away in her bag, and links my arm as we walk back to the house together."
    "I'm not sure that I'll ever be fully comfortable combining guns and girls like this."
    "But for her, it was well worth the effort."
    $ renpy.end_replay()

label gal_aletta_fuck_date:
    call gallery_anonymous50000_setup_hero

    call gal_setup_aletta

    $ game.room = "bedroom1"
    scene bg bedroom1
    $ aletta.set_flag("sex",1,"permanent","+")

    show aletta with dissolve
    "Aletta isn't putting on too much of an act when she strides around, being a forceful bitch at the office throughout the working day."
    "She shows the exact same amount of dominance in the bedroom too, practically dragging me in through the door and beginning to strip me off the moment it closes behind us."
    "I try to return the favour, in between catching sudden and intense kisses that she plants on me at random instants and totally without warning."
    "It feels like all of Aletta's haughtiness and arrogance outside of the bedroom has suddenly been transformed into an insatiable hunger inside of it."
    show aletta underwear
    "And the more layers that I manage to strip off of her, the more aroused and determined Aletta seems to become."
    "But it's when I finally pull off her top and scramble to unhook her bra that she really starts to get delightfully aggressive with it."
    show aletta naked
    "Almost as soon as her sizable breasts are released to stand proud upon her chest, Aletta thrusts them towards me, literally pressing them against me."
    aletta.say "Don't keep me waiting, [mike.name]..."
    aletta.say "I want to feel your hands all over me...starting right here!"
    "I'm more than happy to oblige, taking one of the heavy orbs in each of my hands."
    "As I begin to squeeze and caress her breasts, Aletta almost desperately pulls of the rest of her clothes."
    "I can't keep from staring at her nipples as they stiffen beneath my fingers and move under my thumbs."
    "But at the same time I can hear Aletta starting to pant and moan, as my playing with her makes her want more."
    "She shoves me backwards so that I collapse onto the bed, and then follows me down onto it."
    "I seem to fall back with Aletta atop me the whole time, rather than having her land upon me."
    "And she's clambering over me the whole time, trying to keep a hold."
    if aletta.is_collared:
        "I reach out instinctively and grab hold of the lead dangling from Aletta's collar."
        "She instantly feels the first yank that I give it, stopping her efforts to take the upper hand."
        "Instead, she sits up on her haunches, straddling me just below the waist and awaits further instructions."
        mike.say "That's a good girl, Aletta."
        mike.say "Enthusiasm's all well and good, but you need to wait for my orders first."
        "Aletta looks a little downcast, though she nods her head in submission."
        show aletta blush
        aletta.say "Yes, Master...I'm sorry, Master."
        mike.say "Apology accepted, Aletta."
        mike.say "I'm going to fuck you now, Aletta - would you like that?"
        aletta.say "Oh, yes, Master - I'd like that very much!"
    elif aletta.get_flag_value("sex") == 1:
        "I can't recall how many times I've day-dreamed about fucking Aletta in the past."
        "While watching her bending over the photocopier or crossing her legs in the middle of a boring meeting."
        "Pressing her up against the glass of my office window and making her scream for mercy."
        "But nothing could have prepared me for the experience of having her climb atop me, naked and intent upon having her way with me."
        "I can't help but run my hands up and down her pale-skinned body, tracing her curves."
        "Likewise I keep trying to kiss and nibble at her erect nipples as her breasts sway invitingly above me."
        aletta.say "[mike.name] - I want you to fuck me now."
        aletta.say "And I want you to fuck me hard."
        aletta.say "Have you got that?"
        "What can I possibly do, other than nod frantically and try to do as I'm told?"
    else:
        "Aletta entwines her fingers with mine, and we begin to play a game of each trying to overpower the other."
        "She tries to hold me down, while I try to push upwards and take her nipples in my mouth as she dangles them over me."
        "At the same time, I can feel the moments when the head of my now stiff cock rubs against her lips."
        "She's already slick and I can sense the desire in her each and every time we tease ourselves in this way."
        aletta.say "Ah...[mike.name]...I want you inside of me..."
        aletta.say "Please...don't make me wait for you!"
    "All I can feel right now is the heat of Aletta's slick pussy as it presses against my cock."
    menu:
        "Fuck her pussy":
            $ p= "p"
            show aletta cowgirl
            "It'd be just as easy to slip by dick into Aletta's ass, she's already so well lubricated with sweat."
            "But her pussy just seems to be calling out to me right now, and it's not something that I'm going to ignore."
            menu:
                "Use a condom":
                    $ c = True
                    "At the last moment, I remember to reach out and grab a condom from the ashtray on the bedside table."
                    "I hand it to Aletta, and she nods without saying a word as she tears open the packet."
                    "I can't what she's doing as she reaches down to slip it over my cock."
                    "But the feeling is more than ample compensation for wearing the thing as she wriggles around and takes me inside of her."
                "Don't use a condom":
                    $ c = False
                    "My mind's not able to focus on anything apart from the amazing feeling of Aletta's slick crotch as she slithers around atop me."
                    "All it takes is one or two subtle moves on her part, and she has me just where she wants me."
                    "I suppose it's a happy coincidence that's right where I want to be right now too."
                    "With a little twist of her waist that's translated into a movement of her buttocks, Aletta sinks down onto my cock."
            "Don't take this the wrong way, but Aletta's pussy is a lot like the girl herself."
            "It's impressive and more than a little intimidating at first."
            "But once you get into it, you discover a sensuality that's just as intense hiding beneath."
            "Aletta lowers herself slowly onto me, moaning a little more with each successive inch that enters her body."
            "She's tight, gripping me like a fist at times, but that just makes the sensation all the more intense and enjoyable."
            "Once she's taken me as deep into her as possible, she leans forwards, so that my cock is almost horizontal."
            "Then she begins to move back and forth, slowly at first, but with increasing speed as she uses me to get herself off."
            "Aletta's heavy breasts are being dragged up and down my chest the whole time, their nipples stroking my skin as they go."
            "I hardly have to move a muscle, as Aletta's doing enough to make me pant from the sheer pleasure on her own."
            show aletta cowgirl cum
            "So I keep my hands occupied by stroking her thighs and squeezing her firm buttocks as she works herself towards her climax atop me."
        "Fuck her ass":
            $ p = "a"
            $ c = False
            show aletta cowgirl
            "Maybe it's the devil in me, but as soon as I get the notion of taking Aletta up the ass, I can't think of anything else."
            "I just have to see what the expression on that haughty, arrogant face of hers will look like."
            "So as she reaches down to line my cock up with her pussy, I reach out and grab hold of her wrist."
            "She tries to fight me, but I'm just that bit too strong for her, and I manage to force her hand backwards by the exact amount needed."
            "And then I thrust with the entirety of my weight behind the effort."
            "I know that I've hit the target more from the expression that explodes onto Aletta's face than actually feeling my cock go up her ass."
            "At first it's shock at the sensation, then comes indignation, followed by a wave of embarrassment."
            "But then, finally, her face melts into an almost delirious expression of pleasure."
            show aletta cowgirl cum
            aletta.say "Oh...oh...[mike.name]..."
            aletta.say "You're in my ass!"
            "I can feel the muscles clenching in protest, squeezing my cock in a way that only makes me want to push still further in."
            mike.say "Tell me how it feels, Aletta?"
            "I've begun to thrust in and out of her now, meaning that Aletta can't help but writhe as I fuck her ass."
            show aletta cowgirl ahegao
            aletta.say "It...it feels...incredible!"
            mike.say "Do you like it, Aletta?"
            mike.say "Do you like having my cock up your ass?"
            "She moans again, as I push harder."
            aletta.say "Yes...yes..."
            mike.say "Tell me what you like, Aletta."
            aletta.say "I...I like having your cock up my ass..."
            aletta.say "Please...don't stop...fuck my ass harder!"
            "The combination of being inside of her and hearing those words from her is almost too much for me."
            "I can feel myself cuming a few moments later."
    "I bite my lip and try to remember where I am and what I'm doing."
    "But all I can feel is the approaching climax."
    if p == "p":
        if c:
            "With nothing to hold me back, I feel myself let go inside of Aletta."
            "She makes the moment that much more intense by cuming a second later herself."
            "It's almost too hard to hold onto one another, with us bathed in each other's sweat."
            "But somehow we manage to cling together and ride it out with our faces pressed together, side by side."
        elif not c:
            menu:
                "Cum inside":
                    "I'm no more than seconds away from cuming when I realise that Aletta seems to be struggling with me."
                    "With no way to tell if she's reaching her own peak or trying to separate herself from me, I choose to hold onto her."
                    "I cum no more than a heartbeat later, feeling myself burst inside of Aletta and not moving until it's all over."
                    aletta.say "[mike.name]...you...you came inside me - without a rubber!"
                    "I'm somehow more worried about the tone of her voice than the reality of what I just did."
                    "As I honestly can't remember hearing even a hint of fear in Aletta's voice before this moment."
                "Pull out":
                    "Somehow I still have the presence of mind to pull out before I cum inside of her."
                    "But she's not going to make it easy for me, as Aletta is effectively pinning me down with her entire body."
                    "I wrestle with her for a few seconds, all the time expecting to cum at any second."
                    "Mistaking my efforts for some kind of final embrace, Aletta playfully grapples with me, frustrating my efforts."
                    "In the end I'm forced to twist sideways, casting her off me as I slip out of her and cum at the same instant."
    else:
        "Still burning with shame and arousal, Aletta casts her head back as I cum deep inside of her ass."
        "I can't see her face, but the evidence is clear that she's almost overwhelmed by the sensation."
        "One hand kneads and massages her breasts as if to release some of the pent up energy."
        "The other slides down to her pussy and begins to stroke away in earnest for much the same reason."
    hide aletta
    show aletta naked
    "Aletta collapses into a panting heap, falling half across me as she does so."
    "I don't have the energy to turn her over, and so I do my best to turn our mess of slippery limbs into an embrace."
    "For once, Aletta is still and utterly silent, and I can only assume that she's utterly satiated."
    "And exhausted too - as she slowly begins to make a curious noise that I take a while to identify as snoring."
    "Deep, long and satisfied - Aletta snores a little like a bustling sawmill."
    "Not that I'm complaining, as I quickly discover that I find the sound quite soothing."
    "And it's making me feel sleepy too..."
    hide aletta
    scene bg bedroom1
    show aletta naked
    aletta.say "[mike.name], what would you say to me staying the night with you?"
    menu:
        "No":
            mike.say "Ah...I don't think that'd be a good idea..."
            mike.say "We both have work tomorrow, and coming in together would look a bit weird."
            "I want Aletta to stay, but I'm also not ready to handle everyone in the office knowing we slept together!"
            "Aletta tuts in a disapproving manner and begins to pick up her clothes."
            aletta.say "If that's what you think's best, I won't force myself on you!"
            "She raises an eyebrow at me and shakes her head before walking out."
        "Yes":
            mike.say "Are you kidding, Aletta?!?"
            mike.say "I'd love you to say!"
            "A look of triumph and satisfaction spreads across Aletta's face as she wraps herself around me like an amorous python."
            aletta.say "Why, thank you, [mike.name]...I promise you won't regret it."
            "I can only wonder at that Aletta plans to do to back those words up."
            "But for now, it's enough to know that I've made her happy as she curls up against me to sleep."
            aletta.say "Good night, [mike.name]."
            mike.say "Good night to you too, Aletta."
            "I fall asleep soon after, unable to keep from nestling my head into the comfortable pillow of her breasts."
    $ renpy.end_replay()

label gal_aletta_spanking_start:
    call gallery_anonymous50000_setup_hero
    call gal_setup_aletta
    $ game.room = "personal"
    scene bg personal
    show aletta blush
    aletta.say "It was...me."
    "It takes me more than a couple of moments to actually wrap my head around what Aletta's just said."
    "And even then I'm still not sure why she would even admit to such a thing."
    "I mean sure, she's as human as the next person."
    "But she'd usually rather die than admit as much - especially to me!"
    mike.say "Okay, Aletta - it was you that screwed up, and this mess is your fault."
    mike.say "But I still don't see why you had to tell me yourself."
    mike.say "I mean, what makes me so deserving of this special treatment?"
    "At the mere mention of her favouring me like this, Aletta avoids my eye once more."
    "Wait a minute - is that it?"
    "Does she feel like letting me down is different somehow?"
    aletta.say "I don't know..."
    aletta.say "It just made me feel weird somehow."
    aletta.say "It made me feel like I'd let you down."
    aletta.say "And I thought that saying sorry might make it stop."
    mike.say "And...has it?"
    "Aletta shakes her head, a confused expression on her face."
    aletta.say "I think I need more than that."
    aletta.say "It's like...like I need to feel that I've been told off for what I've done."
    aletta.say "You know...like I've been...punished."
    "Aletta steals a glance at me, the shame clear to see in the cast of her eyes."
    "Is she...is she actually asking me to...discipline her?"
    "Truth be told, I've never seen Aletta in a mood of this kind before."
    "She's awkward, shy and almost desperate for my approval."
    "It's so different from her usual demeanour - and it's also damn hot too!"
    mike.say "You know what, Aletta - I like to think we work in a pretty modern, enlightened kind of environment."
    mike.say "One where we can come to each other and feel free to unburden ourselves of guilt without fear of ridicule or recrimination."
    mike.say "But I also think that, when we do have to resort to discipline, we can be...creative!"
    "At this, Aletta moves closer to my desk, nodding with a sudden interest in my words."
    mike.say "There's no need to get anyone from higher management or HR involved in this, really there isn't."
    "I rise from my desk as I say this, loosening my collar and tie."
    mike.say "I think we could sort it out ourselves, with a token gesture."
    mike.say "A physical demonstration of just how sorry you are..."
    "Aletta is stood right in front of my desk as I sit on it."
    hide aletta
    show spank aletta work spank
    "She leans forward, putting both hands on one side of me, and her knees on the other side."
    "I can hear her breath starting to quicken as I come ever closer."
    "But she makes no attempt to move, only watching with wide, expectant eyes."
    "I come to stand behind her, unable to keep from enjoying the sight of her in that exposed position."
    mike.say "Say if I were to pull down your skirt right now..."
    "I say this as I reach out and do the same, taking the hem of Aletta's skirt in one hand and pulling."
    "The skirt proves to be tighter than I had anticipated, and she gasps as I'm forced to yank it downwards."
    show spank aletta worktop spank
    "But all the same, a few moments later, the inviting curve of Aletta's buttocks are revealed."
    mike.say "And if I were to draw back my hand, like this..."
    "I slowly raise a hand above Aletta's exposed backside."
    mike.say "Then swing it down like this..."
    show spank aletta worktop spank marks
    "The sound of my palm connecting with Aletta's ass is surprisingly loud."
    "For a moment I fear that someone on the other side of my office door must have heard it."
    "But then Aletta lets out a yelp of pain that makes me totally forget about the blow to her buttocks."
    "It's more of a low gasp than an actual scream, and it seems to be loaded with the confused tension she's filled with right now."
    mike.say "How did that feel?"
    mike.say "Was it good?"
    "Aletta nods furiously, glancing back at me over her shoulder."
    mike.say "You want more?"
    "She nods again, biting her lip in anticipation as she looks away."
    "It's hard to remember just how many times I actually spank her after that."
    "But by the time that I'm done, Aletta's cheeks back there are redder than the ones on her face have ever been."
    hide spank
    show aletta blush
    "I leave her standing there, leant over my desk, with her skirt hitched up around her waist."
    "As I walk casually back to my chair, Aletta hurries to tug her skirt back down and pull herself back together."
    aletta.say "Th...thank you, [mike.name]..."
    "I smile warmly, as I sit down."
    mike.say "You're welcome, Aletta."
    mike.say "Come back any time you feel the need to...apologise to me again!"
    "As she hurries to leave, I wonder if Aletta spotted for a moment just how hard my cock is right now..."
    $ renpy.end_replay()

label gal_alexis_fuck_date:
    call gallery_anonymous50000_setup_hero

    call gal_setup_alexis

    $ game.room = "bedroom1"
    scene bg bedroom1

    show alexis
    if not alexis.get_flag_value("sex") >= 2:
        "As I was getting to know Alexis for the second time around and we were feeling each other out, I was always aware of that big question hanging over me."
        "What, exactly, would it be like and probably more importantly, how would I feel the first time we had sex?"
        "Well, let's be honest, it was IF we ended up having sex again."
        "I'm not that cocksure and confident!"
        "But there seems to have been more ups than downs since we started our tentative second attempt at something resembling a relationship."
        "And I don't know if it's the thrill of bedding a former lover on Alexis's part, or that she's mad keen on the guy that I've turned out to be."
        "Either way, we're about to take that next big step and follow up a pleasant date with, I hope, some equally pleasant adult time together."
        "I can also assure you that one of the major things that I don't have an accurate recollection of is just what Alexis looks like naked."
        "This means that I'm totally in the dark as we shut the door to my bedroom behind us and she starts to strip me off with some serious gusto."
        "I return the favour where and when I can, trying to pull off a piece of clothing from what Alexis is wearing."
        "But she always seems to be able to just about twist and turn enough to elude me."
        "Pretty soon I'm totally naked, and she's still looking like she did when we walked in off of the street."
        "Before I can get mad at his blatantly unfair situation, Alexis shoves me in the chest with the flat of her hand."
        "The blow isn't enough to hurt me, but it's more than enough to send me tumbling backwards and onto the unmade bed."
    else:
        "Alexis makes no bones about just how she wants to end the night, leading me straight to the bed, stripping off her clothes as she does so."
        "I'm not going to make the mistake of saying this feels like remembering how to ride a bike, for obvious reasons."
        "But all the same, there's something deeply reassuring about the fact that we've been able to rekindle what we once had in this way."
        "It's almost as though Alexis and I are beyond the need for words in a situation like this, knowing instinctively what each other wants and needs."
        "Then again, when she climbs slowly onto the bed, shaking her arse at me and beckoning with a curled finger, it's not too hard to read her desires!"
        "I know a thoroughly modern guy like me is supposed to be all about the tenderness and the foreplay."
        "But right now, the thought of what's hidden between Alexis's buttocks is crowding all of that right out of my head."
        "And the fact that my cock's already standing to attention means that this is no time to get all woke and fluffy!"
    "I scramble up into a sitting position, about to object..."
    "And it's then that I see the absolutely filthy smile that's spreading across Alexis's face."
    "Still holding my gaze, she begins to pull her top upwards, revealing ever more of her smooth, curving stomach."
    "Well now I feel like a fool - I was about to complain about what turned out to be a private strip-tease, right here in my bedroom!"
    "Alexis winks as quick as a flash before she whips her top off, letting me know that I was right to keep my mouth shut and let her get on with it."
    "As she pulls them free of her top, I see the heavy shape of her breasts moving in sympathy with her arms."
    "They're something that I definitely don't remember, so full and appealing to the eye that I'm sure I simply couldn't have forgotten them."
    "Seeing my eyes widen at the sight of them, Alexis shakes her head in amusement and reaches behind her back to unhook her bra."
    "I swear that they bounce, first down and then back up again as they come free and succumb to gravity."
    "Next she inches down her pants and knickers all at the same time, first one side and then the other until they're bunched up around her ankles."
    "All I can say is that the shape of her legs are well in keeping with her stunning chest."
    show alexis naked blush
    "And her neatly-shaved pussy makes me want to bite my lip in spite of myself."
    alexis.say "I know that you like what you see, [mike.name]..."
    alexis.say "You didn't have to say a word - your little friend went and told on you already!"
    "She comes closer as she says this, casting her gaze down towards my dick, which only now do I see is already painfully erect."
    alexis.say "Aww, look...he's standing to attention for me."
    "She lays herself across my prone form, belly to belly, and then begins to crawl over me."
    "Alexis only stops when she's straddling my waist and has her back to me so that I can't see what she's doing with my dick."
    if not alexis.get_flag_value("pill"):
        menu:
            "Use protection":
                "I can see that Alexis is teasing me now, intent on not letting me know when she intends to let me inside of her."
                "But all the same, I don't want to let the thrill of the moment cloud my judgement and do something we'll both regret later."
                "By stretching my arm out, I can just manage to snatch up a condom from the tray on the bedside table."
                "I toss it to Alexis, who catches it with impressive ease and rips the packet open, before I feel her slide it over my cock."
                $ c = True
            "Don't use protection":
                "Alexis isn't going to let me see what she's doing, and that means I won't know that I'm inside of her until she lets me in there."
                "She's already teased me and got me so unbelievably hot, that I can't think of anything else but actually getting to have her now."
                "Each second that she makes me wait longer feels like a new kind of torture."
                "The only possible relief is to feel myself finally sinking into her."
                $ c = False
    else:
        $ c = False

    menu:
        "Doggy":
            hide alexis
            show alexis doggy
            "But now that I'm as naked as Alexis and clambering after her onto the bed, a real dilemma presents itself."
            "Taking one buttock firmly in each hand and parting them slightly, I'm presented with the option of two different goals."
            "Each one looks just as inviting as the other, and I just can't seem to feel the pull towards either of them!"
            menu:
                "Fuck her ass" if not c:
                    "I guess that I'm just feeling a little more adventurous than usual, and wanting to see if Alexis is the same way inclined."
                    "That's why I aim my cock at the tight little target of her asshole and begin to push my way inside."
                    "My first clue that Alexis was not expecting this in the slightest comes in the form of a sudden squeal of surprise."
                    "She makes an instinctive move to crawl away from me, but I counter this by taking hold of her around the waist."
                    show alexis doggy ass pain
                    alexis.say "Ah...[mike.name]!"
                    alexis.say "What are you doing?!?"
                    "I don't give her the luxury of an answer, partly for fear of her begging off and partly because I'm already an inch inside of her."
                    "Alexis squeals again as I push in still further and her own muscles begin to help my progress."
                    "It feels almost as if her body is betraying her and wanting me in there more than her brain right now."
                    alexis.say "[mike.name]..."
                    alexis.say "Oh...[mike.name]...you're in my ass!"
                    "Her voice melts from a pained cry and into a deeper tone of surrender as she says this."
                    "And at the same time I can feel her body relax and begin to shudder as she passes through the pain barrier."
                    "I take it slowly now, moving in and out of Alexis in a smooth, firm motion."
                    "The sensation of her ass as its muscles squeeze my cock is something else, and I want to savour every moment that I can."
                    "Alexis too is succumbing to the experience, looking back over her shoulder at me the whole time."
                    alexis.say "Uh...ah...yeah..."
                    alexis.say "Please...please fuck my ass!"
                    "This is the last thing that she manages to say, before her tongue actually begins to loll out of her open mouth."
                    "I watch as Alexis's eyes glaze over and roll up into the back of their sockets."
                    "Right before my eyes, I see her turn into a mass of animal instincts and carnal appetites."
                    "She loses first the ability to speak and then the means to keep her mind focussed on the moment."
                    "Seeing her sink into such a state of ecstasy only serves to push me firmly in the same direction."
                    "And it's only a matter of seconds before I feel myself cuming."
                    menu:
                        "Cum inside":
                            "Alexis is out of it badly, but the truth is that I'm not too far behind her either."
                            "And as I let go inside of her ass, I couldn't pull out even if I wanted to."
                            "So instead I use the last of my strength to make one last push into Alexis."
                            "She grunts and moans in response to this, collapsing onto her face as I force her forwards."
                            show alexis doggy ass pain cum
                            "This means that the last of the sounds she makes are muffled by the pillow into a vague mewling."
                            "And she likely doesn't hear me panting and gasping for breath either."
                        "Pull out":
                            "Just as Alexis is starting to fall forwards, her arms giving out on her, I move backwards."
                            "The effect of this is that my cock is strained against the walls of her ass for a moment."
                            show alexis doggy nodick pain cum
                            "And then it literally pops out of her with a sound that's far from masculine or sexy in nature."
                            "But she hardly notices the noise, as this last few seconds of pressure makes Alexis grunt in a less than feminine manner too!"
                            "I doubt she feels it when I cum all over her buttocks and thighs as she lays slumped before me either."
                "Fuck her pussy":
                    show alexis doggy pussy pleasure
                    if c:
                        show alexis doggy condom
                    "Call me a traditionalist if you like, but when I see the slick and already glistening lips of Alexis's pussy, my mind's made up."
                    "Angling my cock down just enough to be sure of missing her asshole, I slide the head along the length of her folds."
                    "Alexis responds almost in the same moment, lowering herself instinctively and letting out a deep moan as she does so."
                    "Somehow we manage to time things just right, meaning I find myself pressing on the right point at the right time."
                    "My cock slips straight into Alexis, and she instantly lowers herself further still."
                    "Hungry for all that she can take, my cock sinks into Alexis until it can go no further."
                    alexis.say "Oh, [mike.name]..."
                    alexis.say "God but I missed the feel of your cock inside of me!"
                    "Talk like that would be enough to get a guy to give his best coming from almost any girl in her current position."
                    "But there's just something about it coming from Alexis's lips that makes me want to try that much harder!"
                    "I start to move, slowly at first, enjoying the sensation of how tight she feels around my cock."
                    "And then I begin to add more speed and force to my thrusts, sensing the changes in her reactions as they have an effect."
                    "The more I give her, the more Alexis seems to want to take, soaking it all up like a sponge."
                    "With each and every new effort that I put in, she lowers herself a little more, spreads a little wider."
                    "It's almost as though she's becoming more of an animal with each second that passes."
                    "The noises that she's making by now are certainly adding to the effect too."
                    "I can hear no more clear words coming from Alexis's lips, juts groans and cries."
                    "But even these are becoming more muffled and indistinct as he face is pushed ever further into the pillows."
                    "Normally I'd be keeping myself aware of how close my partner seemed to be to cuming."
                    "Yet for some reason, I can't think of anything but continuing to pound away at Alexis."
                    "Am I trying to make up for lost time?"
                    "Or somehow stake a claim in her so deep that she'll never leave me again?"
                    "Either way, I can't keep this pace up for much longer."
                    "And pretty soon I feel myself on the brink of cuming..."
                    menu:
                        "Pull out":
                            "At the very last moment I manage to shake off the haze that's settled over my mind."
                            show alexis doggy pleasure nodick cum
                            "I push Alexis forward at the very same moment that I pull myself backwards."
                            "The result is that my cock is yanked out of her and instantly bobs upwards as it comes free."
                            "A second later I cum without warning, spattering the whole thing down over Alexis's backside."
                            "I watch as it runs down and over her thighs, listening to the sound of us both panting in exhaustion."
                        "Cum inside" if c:
                            "I don't even try to pull out of Alexis as I finally cum, safe in the knowledge we used protection."
                            "The result is that she feels every last moment of what follows, right until the final second."
                            "She's breathing heavily and clearly exhausted, Alexis still finds the energy to glance back over her shoulder at me."
                            "The look of satisfaction on her face is more than enough to make wearing the condom worth the effort."
                            "Though her cheeks are flushed with colour and her hair a veritable rat's nest, I've rarely seen Alexis looking happier."
                        "Cum inside" if not c and alexis.get_flag_value("pill"):
                            "I pause for a moment, trying to steel myself to pull out of Alexis, as much as I want to keep going."
                            "Sensing my hesitation, she looks back over her shoulder at me."
                            alexis.say "Don't stop...not now!"
                            alexis.say "I'm on...the pill...remember!"
                            show alexis doggy pussy pleasure cum
                            "Breathing a sigh of relief that soon turns into a gasp of release, I finally let myself go."
                            "I cum inside of Alexis, enjoying the sensation of doing so with nothing at all between us."
                        "Cum inside" if not c and not alexis.get_flag_value("pill") and alexis.is_visibly_pregnant:
                            "I pause for a moment, not sure of whether I should go on or pull out before it's too late."
                            "Sensning my hesitation, she looks back over her shoulder at me."
                            alexis.say "Don't stop...not now!"
                            alexis.say "You can't...get me...more pregnant!"
                            show alexis doggy pussy pleasure cum
                            "I shake my head, realising that she's one hundred percent right."
                            "Pushing on, I feel the weight of Alexis's belly beneath her as I finally cum."
                            "She takes all of it, everything that I have."
                            "And then finally collapses, hugging her stomach in a protective embrace."
                        "Cum inside" if not c and not alexis.get_flag_value("pill") and not alexis.is_visibly_pregnant and alexis.love < 180:
                            "I can feel myself about to cum, but I try to hide the signs as best I can."
                            "But the fact that I'm currently balls deep inside of Alexis means that she's in a unique position to sense what's happening."
                            alexis.say "Uh...[mike.name]...[mike.name]..."
                            alexis.say "Are you gonna..."
                            show alexis doggy pussy pleasure cum
                            "I let go at the very same moment that she says this, moaning as I fill her."
                            hide alexis
                            show alexis naked angry
                            alexis.say "Ah...ah...shit, shit, shit!"
                            alexis.say "Shit - you came in me, you stupid bastard!"
                            "I'm in no fit state to reply, as Alexis scrambles around beneath me."
                            "She keeps up a litany of curses as she wriggles off of my already slackening cock."
                            "And if looks could kill, I'd be needing the services of an undertaker right now..."
                        "Cum inside" if not c and not alexis.get_flag_value("pill") and not alexis.is_visibly_pregnant and alexis.love >= 180:
                            "I can feel myself about to cum, and so I make to pull out of Alexis before it's too late."
                            "But at the sensation of me doing so, she looks back at me and shakes her head urgently."
                            alexis.say "Ah...[mike.name]...no, don't!"
                            alexis.say "Please...don't..."
                            "I know that I should ignore her and do as I intended to."
                            "But the look on her face is so desperate and so full of pleading..."
                            "In the moment that I'm weighing up Alexis's plea, I feel myself finally lose it."
                            show alexis doggy pussy pleasure cum
                            "Even if I hadn't known it myself, the sound of Alexis almost screaming in delight would have told me all I needed to know."
                            "She rides me to the last, making sure that every last drop is spent as deep inside of her as possible."
                            "And then she slides off of me, a look of pure bliss and happiness spreading across her face as she does so."
        "Reverse cowgirl":
            "I can see now why Alexis was so keen to get herself into this particular position before we got to this point."
            "The fact that I can't see a thing of what she's doing save for the motion of her back and buttocks means that I'm constantly guessing just what she'll do next."
            "At first she does nothing more than caress my cock with her hands, hinting that she might not let me inside at all."
            "And then she leans forward and draws the head along the length of her pussy, from the top to the bottom."
            "The sensation is incredible, and I can tell instantly that she's more than slick and ready for me right now."
            "That knowledge only serves to frustrate me even more, as Alexis still refuses to allow me inside."
            "She teases me until I think that I'm going to lose control and simply cum in the palm of her hand."
            "And a sly glance over her shoulder let's her know that's just where she's brought me to."
            menu:
                "Fuck her pussy":
                    hide alexis
                    show alexis reverse
                    if c:
                        show alexis reverse condom
                    "So only then does she finally raise herself just enough to allow my cock to push against her lower lips."
                    "Alexis doesn't have to try hard now, we're both more than ready and her weight means that she takes me in one smooth and sensational movement."
                    "The feeling of being inside of Alexis's pussy is incredible, like we're picking up where we left off."
                    $ p = True
            "Suddenly, where I'd been kept in suspense for so long, the sense of release and satisfaction is simply immense."
            "I can hear myself groaning with release, uttering words that come totally without conscious effort."
            mike.say "Oh, Alexis...oh, fuck!"
            "She looks back at me once more as she rides my cock mercilessly."
            "The look on her face speaks volumes, as her eyes flash with the exact same kind of ecstasy I can feel in my own body right now."
            "I reach out and take hold of her just below the waist, my hands kneading her buttocks compulsively."
            "Alexis moans in approval, and I respond by squeezing her with more force still."
            "By this point I don't honestly know if I'm trying to make her scream or else drag her down harder onto my cock."
            "All I know is that I couldn't care less in this moment about what Alexis might have done to me in the past."
            "All of the pain and the feelings of betrayal, none of them come close to being as important as what I'm feeling here and now."
            "I feel like every new burst of sensation and pleasure is serving to make me forget about what went before, like it's reminding me of my true feelings for her."
            "That's it, the knowledge that I can't go on any further hits me like an epiphany."
            if p and c:
                "I don't know how close Alexis is to reaching her peak."
                "But right now, all I can think about is the fact that I'm right on top of mine."
                "I feel myself go, and this in turn makes me thrust even more forcefully into Alexis."
                "She almost bucks as she rides my cock now, throwing her head back so that her hair flies this way and that."
                "I can't tell if she came at the same time, as my own head is now buried amongst the pillows, and all I can see is the ceiling."
            elif p:
                menu:
                    "Cum inside":
                        show alexis reverse pussy
                        "Alexis begins to sense that I'm on the verge of cuming, and I feel her try to pull away."
                        "Instinctively, my hands shoot out and grab hold of her, preventing any chance of escape."
                        alexis.say "Ahh...[mike.name]...you're going to..."
                        "It's at that very moment that I lose myself inside of her, my fingers digging into the soft flesh of her buttocks as I do so."
                        alexis.say "Oh...oh...[mike.name]...you came inside of me!"
                    "Pull out":
                        "Somehow my common-sense seems to be able to overcome the urge to just keep on going until the inevitable end."
                        "At the last moment possible, I take a firm hold of Alexis around the waist and push her forwards whilst pulling myself back."
                        "I hear her moan in unconscious disappointment as my cock slides out of her and springs free once more."
                        "A split-second later, I finally cum, showering Alexis's back and buttocks."
                        "She's left crouching on the bed, panting in exhaustion and covered in my quickly cooling cum."
            else:
                "Somehow my common-sense seems to be able to overcome the urge to just keep on going until the inevitable end."
                "At the last moment possible, I take a firm hold of Alexis around the waist and push her forwards whilst pulling myself back."
                "I hear her moan in unconscious disappointment as my cock slides out of her and springs free once more."
                "A split-second later, I finally cum, showering Alexis's back and buttocks."
                "She's left crouching on the bed, panting in exhaustion and covered in my quickly cooling cum."
            "It's an odd feeling in the aftermath, almost as though I didn't know what to expect once Alexis and I had finally done it together again."
            "There's no sense of anti-climax, just more a stillness and satisfaction that's a surprise after the passion with which we just made love."
            "But maybe that's better than a mad sense of carnal desire, maybe it's a sign that there's more to this than blind passion."
            "I guess that we'll just have to wait and see if I'm right."
    hide alexis
    scene bg bedroom1
    show alexis naked
    menu:
        "You should leave":
            mike.say "I am done with you and I have to get up early tomorrow, you should leave."
            "The sex was beyond incredible."
            "Frowning a little, Alexis straightens and shrugs, then goes to collect her clothes from where she'd let it fall earlier."
            "She then heads up the stairs."
        "You should sleep here":
            mike.say "You can stay and sleep here."
            "We curl up spooning together in bed, drifting toward sleep."
    $ renpy.end_replay()

label gal_alexis_event_02:
    call gallery_anonymous50000_setup_hero

    call gal_setup_alexis

    $ game.room = "restaurant"
    scene bg restaurant
    show alexis date
    "I've almost forgotten all of the things that Alexis has done to irritate me tonight."
    "That is until I hear a deep, impossibly masculine voice intruding on the moment."
    man_say "Damn, girl - you're something else!"
    "I look up to see a guy towering over me that instantly makes me almost jump in my seat."
    "He's well over six feet tall, built like a professional athlete and shows off rugged good looks as he smiles down at Alexis."
    "She's already returning his smile, soaking up the adoration of this ebony demi-god that's decided to crash our private dinner."
    show alexis date flirt
    alexis.say "Aww...that's so kind of you to say!"
    alexis.say "Tell me, do you work out?"
    alexis.say "I mean, you look like you must play ball or something, right?"
    "I can't believe that she's actually flirting with this guy, right in front of me!"
    "I know we kind of, sort of said this wasn't really a date."
    "But we both know that it kind of, sort of actually is!"
    "I could speak up, but then this is supposed to be something that's not quite a date."
    "I don't really have any right to stop Alexis from talking to whoever she chooses."
    man_say "That's right, I play quarterback - you're a very perceptive young lady, you know that?"
    alexis.say "Let's just say that I have a lot of experience when it comes to spotting a pedigree athlete!"
    "The stranger beams at the compliment, but then seems to notice me for the first time."
    man_say "Oh, my apologies - I didn't see your man there."
    alexis.say "Who, [mike.name]?"
    alexis.say "Oh, he's okay - we're old friends catching up on old times."
    man_say "That's cool...but don't forget to keep some space aside for NEW friends?"
    man_say "You know what I'm saying?"
    "With that he walks off and leaves us alone again."
    hide alexis
    show alexis date
    "We continue eating, but the tone of conversation is more muted now."
    "I could make an effort to inject new life into it, but the sight of Alexis flirting so openly in front of me makes me wonder what the point would be."
    "She's practically made it clear to me with that one act that this isn't some desperate attempt on her part to make things right between us."
    "Maybe the best I can hope for is to come out of this in one piece and with her as a kind of platonic friend, one that I can easily make excuses not to see ever again?"
    hide alexis
    "Just before we order dessert, Alexis excuses herself to go to the bathroom."
    "I don't notice how long she's been gone until the waiter comes back a second time to ask if we're ready to order yet."
    "Telling him to come back in five minutes, I begin to wonder what's keeping Alexis."
    "I get up as discreetly as I can and hurry over to the toilets."
    "It's only then that I realise I have absolutely no idea of how to check on Alexis in the women's bathroom."
    "I can't start hammering on the door or shouting her name, and walking straight in just isn't an option either."
    "In the end I settle for going into the men's bathroom instead, hoping that the wall between the two will be thin enough for me to hear what's happening on the other side."
    "But as soon as I walk in through the door, I disturb one of the waiters, who jumps at the sight of me and quickly scuttles out."
    "For a moment I can't make sense of it, thinking that restaurants usually have toilets in the back for staff."
    "It's only when I hear the sounds coming from the last cubicle that I begin to understand what he was actually doing in here."
    "The groans and moans emanating from behind the locked door can mean only one thing."
    "And I think that I'd honestly made up my mind what I was going to see, even before I walked into the second-to-last cubicle and stood on the toilet seat to peer over."
    show alexis reverse toilets dickin
    "There's the stranger that stopped at our table not twenty minutes ago."
    "And there's Alexis, riding him like her life depended on it."
    menu:
        "Watch them":
            "I should walk away from this, or at least have the balls to interrupt them."
            "But instead I find myself compelled to remain silent and watch as they fuck in the next stall."
            "I don't get to see everything, as I've evidently walked in on them while they're in the middle of it all."
            "Both of them are stripped naked, the stranger sitting astride the toilet and Alexis straddling his considerable lap."
            "Neither of them speaks, and they're trying to keep as quiet as possible, though not really succeeding."
            "I suppose it won't surprise you to learn that the guy's cock is simply massive."
            "It stands erect and proud, perhaps an inch below Alexis's pussy as he literally holds her above it."
            "Though I can see her naked body without any kind of impediment, I keep finding myself drawn back to the expression on Alexis's face as she's lowered slowly onto the waiting cock."
            "It's not one that I can ever recall seeing her show before, desperate, needy and almost, well...almost shameful."
            "I watch as she bites her lip, almost expecting to see blood flow, in an effort to keep quiet as she slides down onto the huge cock beneath her."
            "This isn't a long, drawn out instance of making love."
            "It's just two strangers fucking for the thrill of it in a toilet."
            "The stranger holds the underside of Alexis's thighs so that he can more easily lift her up and down on his manhood."
            "And with every thrust, she gasps more loudly, while her face becomes ever more flushed, her eyes more distant and cold."
            show alexis reverse toilets dickin pussy
            "It's not long before the guy cums inside of her, filling Alexis to the point where it begins to leak out even before he pulls out of her stretched pussy."
            show alexis reverse toilets dickout creampie ahegao
            "Her head lolls like that of a puppet with severed strings, and her tongue lolls out of her open mouth."
            hide alexis
            "Sensing that the end is fast approaching, I hop down from my perch as quietly as I can manage and hurry back to our table."
            "When Alexis returns a few minutes later, I try not to notice the signs of dishevelment that she's not been able to hide."
            "The conversation is muted from then on, but I decide to play along with her excuse of being tired."
            "We see out the end of the meal with this pretence of ignorance still going on."
            "But all the time, my mind is racing thanks to what I've seen and the things that it could imply."
    $ renpy.end_replay()

label gal_alexis_event_03:
    call gallery_anonymous50000_setup_hero

    call gal_setup_alexis

    $ game.room = "cinema"
    scene bg cinemaroom

    "By the time we're sitting in our seats, watching the trailers, I can already feel my eyes starting to close."
    "The dark theatre, plush seats and the way a film takes you out of reality all conspire to send me off to sleep."
    "All too soon I feel myself sinking into that weird place between sleep and waking."
    "That place where nothing seems to make sense and thoughts stretch into strange shapes without any effort whatsoever."
    "I don't know how long I'm actually asleep, but I don't get an elbow in the ribs, and so must not have been snoring."
    scene bg black with dissolve
    $ renpy.pause(0.1)
    scene bg cinemaroom with dissolve
    "And so when I finally wake up, I have literally no idea where I am for a good few minutes."
    "But slowly it starts to come back to me that I'm sitting in the cinema, with Alexis by my side."
    "Suddenly realising that I probably need to make an urgent apology to my date, I turn to look in her direction."
    "At first I think that she must have got up and slipped out to the bathroom or to refill her drink."
    "As when I gaze over, I can't see her in the seat at all."
    "But then I see something moving in the seat, and realise that she is one row further down the room."
    "The reason that I couldn't see her at first was because she's hunched over for some unknown reason."
    "There's an odd sound coming from down there too."
    "And at first I think she must be in the act of retching or actually throwing up, head between her knees."
    "Concerned for her well-being, I lean over a little to see what's going on."
    show alexis movie BJ
    "It's then that I see the guy sitting on the other side of her has his flies undone."
    "And worse, Alexis's head isn't between her knees at all."
    "It's actually buried in the lap of a complete stranger."
    "I can't believe what I'm seeing - she's giving him a blow-job while sitting right beside me!"
    menu:
        "Watch them":
            "All it'd take is for me to say something that one or both of them could hear."
            "Or a simple tap on the shoulder would break the spell for good."
            "Though I have no idea what would happen in the seconds that followed..."
            "But for some reason, I do neither and simply continue to watch."
            "After the way in which Alexis betrayed me when we were dating as kids, I should be outraged."
            "And yet I keep on staring at the undeniable evidence that she hasn't changed one bit."
            "Maybe it's because, before this moment, I'd never seen the evidence with my own eyes?"
            show alexis movie BJ up
            "But whatever the reason, I can't stop watching in rapt disgust as her head bobs up and down in the guy's lap."
            "I make sure not to turn my head in their direction, trying to keep from being seen."
            "Still I can make out the fact that the stranger has his his head leant back, clearly enjoying the treatment."
            "Why am I watching this?!?"
            "She's making a fool out of me in public, and I can't tear my eyes away from the very act that's doing it!"
            show alexis movie BJ down
            "I can feel my breathing becoming heavier as the blow-job becomes more intense."
            "My heart's pounding in my chest and the blood's pounding in my ears."
            "Oh god - am I actually getting off on this?"
            "Is the real reason that I was so destroyed by Alexis's cheating the first time round not because of the infidelity?"
            "Was it really because of the fact that I couldn't watch as she did so?"
            "By now, the guy on the other side of Alexis is starting to make a desperately suppressed sound."
            "At the same time, his hands are clutching at the arms of his seat."
            show alexis movie BJ cum
            "No doubt he's moments away from cuming, and doing it right inside of her mouth too!"
            "Before I have time to form another thought, he stiffens and Alexis makes a muffled gagging sound of her own."
            "I watch out of the corner of my eye and with rapt fascination as she swallows every last drop of his cum."
            "And then, without a single word passing between them, it's all over."
            hide alexis
            show alexis
            "Alexis sits up and come back to her seat while the guy begins to fasten up his flies."
            "I hastily put my head back on my shoulder and close my eyes, feigning sleep."
            alexis.say "Hey, sleepy-head!"
            mike.say "Huh...what the hell..."
            "Alexis laughs out loud, apparently buying my efforts to appear asleep."
            alexis.say "I can't believe it - you slept through the whole film!"
            mike.say "Wow...I must have been more tired than I thought!"
            "Still distracted by my own thoughts, I'm taken by surprise when Alexis kisses me without warning."
            "I return the gesture, almost completely as a reflex action and with no hesitation, despite what I've seen her do."
            "But then she goes further, sliding her tongue into my mouth and stepping into the kiss with more passion."
            "At first I barely notice the hints of it still on her tongue even now."
            "It only becomes apparent to me just what that odd, elusive taste is a couple of moments later."
            "His cum...that's what it is."
            "I can taste the last remnants of it on Alexis's tongue as she kisses me!"
            "Alexis jokes about my nodding off as we get up and leave the theatre."
            "But she never once mentions what she was doing while I was supposedly asleep."
            "I see her exchange a furtive glance with the guy himself as we pass in the lobby."
            "But she seems happy to think that she's gotten clean away with it."
            "And if I'm honest, that's not even what's troubling me the most right now."
            "I'm more concerned by the fact that I just sat there and watched!"
        "Confront her":
            hide alexis
            show alexis surprised
            mike.say "Alexis - what the fuck are you doing?!?"
            "I honestly have no idea how loud my voice is when I stand up and shout this out."
            "But I know that I'm shouting, and that it comes at a particularly queit point in the film too."
            "This means that everyone in the place sees my silhouette appear on the screen and hears what I said with perfect clarity."
            hide alexis
            "I only know this because of the numerous voices I can hear, raised in either surprise or objection."
            "My own eyes are not looking around though, as they're solely focussed on Alexis and the object of her most intimate attentions."
            "The guy is already making a clumsy effort to force her head out of his lap, as if this will make a difference of some kind."
            "Who knows, maybe he's hoping that he can convince me he just looked down and realised what was going on for the first time?"
            "His haste to shove her off of his exposed cock means that Alexis is sent sprawling onto the floor between the rows of seats."
            show alexis
            "She lands in an undignified heap, coughing and choking from having his dick unceremoniously yanked out of her mouth."
            "The guy starts to mutter something that might either be an apology or a half-arsed attempt at an explanation of some kind."
            "But I ignore him, only interested in what Alexis has to say for herself."
            mike.say "Jesus, Alexis - are you that hungry for cock?"
            mike.say "I guess I should be grateful that you at least waited until you thought I was asleep!"
            alexis.say "[mike.name]...I...I can..."
            "By now the house lights have come up and other patrons are yelling in annoyance at the disturbance we've caused between us."
            "Still others are openly laughing and pointing, amused at Alexis and the other guy being caught in the act."
            "Out of the corner of my eye, I can see cinema employees starting to come down the aisle."
            "Looks like this might be a good time to think about leaving."
            mike.say "Ah, shut up, Alexis."
            mike.say "Whatever bullshit you've got to say, I don't want to hear it."
            mike.say "You were always better at using you mouth to suck cock anyway..."
            scene bg cinema with dissolve
            "And with that, I turn my back on her and storm out of the theatre."
            "I don't stop until I'm out of the cinema and standing on the street."
            "Without a thought for Alexis, I hail a cab and jump in."
            "Maybe she can convince the guy who's dick she was just sucking to give her a ride home."
            "Whatever he asks for in way of payment, I'm sure she'll willingly oblige."
    $ renpy.end_replay()

label gal_alexis_event_04:
    call gallery_anonymous50000_setup_hero

    call gal_setup_alexis

    $ game.room = "beach"
    scene beach_day
    menu:
        "Is Alexis wearing the sexy swimsuit?"
        "Yes":
            $ alexis.set_flag("sexyswimsuit")
        "No":
            pass

    show alexis happy
    alexis.say "Anyway, I'm thirsty."
    alexis.say "So I'm going to grab some water from the kiosk over by the dunes."
    alexis.say "You want anything?"
    mike.say "Sure, grab me one too."
    hide alexis
    "I watch Alexis walk a little way off, and then lay back down again."
    "The kiosk that she mentioned isn't too far, so she should be back in a couple of minutes at the most."
    "And so by the time she's been gone a good fifteen minutes, I'm beginning to get worried."
    "There's no way that it should be taking her this long to grab a bottle of water and get back here."
    "Call me paranoid, but I can't help thinking that something bad might have happened to Alexis."
    "I stand up, glancing around in the vain hope that she'll appear the moment I do so."
    "But there's still no sign of her, and so I set off in the direction of the kiosk, hoping to bump into her on the way."
    "It doesn't take me long to arrive at my destination, or to see that Alexis isn't here either."
    "By now I'm beginning to get worried, and I wonder if she's walked on to another kiosk to get water instead."
    "The quickest way I know to reach the next one is the path that runs along the back of the beach-huts and in front of the dunes."
    "So I make straight for it, my head already filling with worst case scenarios as to what I might find along the way."
    "I've not gone far when I hear the sound of voices a little way off of the path."
    "Thinking that it might be Alexis, or at least someone that's seen her pass this way, I head in their general direction."
    "But as I get closer, my pace slows and I start to move as quietly as I can."
    "One reason for this is that I soon pick out two of the voices as male and pretty surly in tone."
    "The other is that I recognise the second as female, and more importantly as belonging to Alexis herself."
    "Fearing that she might be about to get mugged, or worse, I creep closer and strain to see what's happening."
    "What I do see makes me feel a surge of anger and prepare myself to come to Alexis's aid."
    show alexis beach MMF mike
    "She's bent over in between the two guys I could hear just now, swimsuit around her ankles and breasts exposed."
    "They guys, who look like a couple of typical gang-bangers, both have their cocks out and are clearly rater excited."
    "I'm horrified by what I see, convinced that I've stumbled upon Alexis the moment before they were about rape her."
    "But the I see her face for the first time, and notice that she's actually wearing a sultry smile."
    "Alexis licks her lips in anticipation as one cock looms towards her mouth and the other her ass."
    "Whatever the hell's going on here, it's certainly not being done against her will!"
    menu:
        "Watch them":
            "I know that I should say something, break this up before it goes too much further."
            "But for all the horror that the sight of it inspires in me, there's an equal amount of fascination too."
            "Maybe it's because of all the time that my mind's spent dwelling on the thought of Alexis betraying me."
            "Or maybe I'm just a far bigger pervert than I ever imagined possible."
            "Either way, once I pause long enough to be sure that she has a cock in her mouth and her ass, I can't keep from watching."
            "One thing I know for certain is that it can't be lack of experience that makes me stay still and silent."
            "I've been in the same position as each of those guys in the past, and I know just how good it feels."
            "But somehow the sight of them basically turning Alexis into a human spit-roast between is something I can't tear my eyes away from."
            "Neither of them is gentle, the one with his cock in her mouth thrusting suddenly and the other pushing mercilessly into her ass."
            "And yet none of this rough treatment at both ends of her body does anything to lessen Alexis's pleasure."
            "Indeed, she seems to positively revel in the way she's being manhandled."
            "The more the one cock is forced into her mouth and the other between her buttocks, the more she seems to like it."
            "When she isn't gagging, Alexis makes low, muffled moaning sounds around the cock she's sucking."
            "Likewise, her body trembles and quivers each time the other man rams his hips against her buttocks."
            "I can feel my mouth going dry at the same time as my cock is getting ever harder."
            "I slip a hand into my shorts and begin to stroke myself as Alexis takes ever more from each man."
            "The heat of the day and the way she's being used means that she's almost dripping with sweat by now."
            "Every motion of her head and slapping of her ass sends her pendulous breasts swaying in time."
            "And in that moment, I see beads of sweat running down them and collecting to drip from her painfully erect nipples."
            show alexis beach MMF mike face pussy
            "Then, without warning, they both cum within mere seconds of one another."
            "Neither spares as much as a seconds thought for Alexis herself, simply using her as a vessel for what follows after."
            "She chokes on the cum being spurted down her throat in one second."
            "And then her body jerks as the muscles of her ass convulse from the same being done to it."
            "I see Alexis's legs buckle and then collapse beneath her as they pull out a moment later."
            "Having got their use out of her, neither of the men as much as pauses to say a word to Alexis."
            "Instead, they seem to be amused by the sight of her as she lays there before them."
            "Slipping their cocks back into their shorts, they wander off, laughing to each other as they go."
            "Used, abused and then abandoned, Alexis is left in a helpless, writhing mess."
            "Slick with a mixture of sweat and cum, she coughs and hacks until she spits out the last of what she was made to swallow."
            "In all my life, I don't think I've ever seen a woman so utterly degraded as she is right now."
            "And it's only when I feel myself cuming too that I realise I've been gratifying myself to the same sight the whole time."
            hide alexis
            "Unable to make sense of the conflicting emotions that this inspires in me, I turn and hurry back to the sand."
            "All the way I feel sure that all it'll take is one look at me for everyone to know what just took place back there."
            "But of course, no one suspects a thing."
            "I lay myself back down on the towel and try to regain control, waiting for Alexis to show herself again."
            show alexis blush
            "When she finally does come back, she's done a remarkable job of cleaning herself up."
            "And from the expression on her face, I could almost believe nothing out of the ordinary took place while she was gone."
            "If, that is, I hadn't seen it with my own eyes..."
            alexis.say "You wouldn't believe the time I've had!"
            mike.say "Oh, really?"
            "I glance nonchalantly at my phone and then adopt an expression of feigned surprise."
            mike.say "Wow, Alexis - you've been gone for ages!"
            alexis.say "Like I don't know that!"
            alexis.say "The place was out of water, and so I had to walk all the way to the next kiosk."
            alexis.say "Which took all this time..."
            mike.say "You do look pretty sweaty, Alexis!"
            mike.say "And were they out of water too?"
            "At the reference to the suspiciously absent bottle of water she supposedly set out for, Alexis looks more than a little furtive."
            alexis.say "I...ah...had to drink it on the way back...sorry!"
            mike.say "It's okay, Alexis - you look like you needed it more than I did!"
            "And with that, I let the matter drop."
            "But the mere thought of Alexis, slick and crawling around in humiliation, is enough to get me hard for days afterwards."
        "Confront her":
            hide alexis
            mike.say "Alexis - what in the hell do you think you're doing?!?"
            "At the very same moment, all three of them freeze and look in my direction."
            "The expressions of surprise on the faces of the two guys are quite something to behold."
            show alexis surprised
            "But they pale in comparison to the look of horror I see plastered on Alexis's features."
            "I swear that the one cock is no more than an inch into her mouth."
            "And as for the other...well, I'd rather not know just how far that one's made it before stopping."
            mike.say "I mean...I know WHAT you're doing."
            mike.say "That's pretty obvious..."
            mike.say "I suppose what I mean is WHY are you doing it?"
            "For some reason, Alexis chooses this as the moment to flinch away from the proffered cocks."
            "The sudden movement makes it look as though she's only just realised what they actually are."
            "She covers her naked breasts with one hand as well, fumbling to pull up her swimsuit with the other."
            alexis.say "Shit...shit...shit!"
            alexis.say "You weren't supposed to see any of this..."
            "Rather than being disappointed to have been denied their prize, the gang-bangers instead appear amused by the awkward situation."
            "They say nothing as they slip their dicks back into their shorts."
            "Indeed they appear to enjoy the way in which Alexis is being humiliated right in front of them."
            mike.say "Funny, Alexis - that's just the kind of impression I got myself!"
            "I turn and start to stalk back to the beach, leaving her to hurry after me as she tries to make herself at least appear decent."
            alexis.say "[mike.name]...wait!"
            alexis.say "Don't you think we should at least talk about what just happened?!?"
            "Even the sound of her voice makes me picture those lips, pursing as the cock comes towards them..."
            mike.say "No, Alexis, I don't."
            mike.say "I think we should grab our stuff and you should call a taxi to take you home."
            mike.say "Can you manage to do that without fucking the driver, huh?"
            "And with that, I walk off to collect my things."
    $ renpy.end_replay()

label gal_anna_fuck_date:
    call gallery_anonymous50000_setup_hero

    call gal_setup_anna

    $ game.room = "bedroom1"
    scene bg bedroom1
    menu:
        "Is Anna submissive?"
        "Yes":
            $ anna.sub.max = 200
            $ anna.sub.val = 200
        "No":
            $ anna.sub.val = 0

    if not anna.flags.sex:
        "I close the bedroom door behind Anna, still not quite believing we're going to do this."
        "I try to look confident, but my smile ends up being too much."
        show anna happy
        "Anna can't help giggling, which sets me off laughing too."
        menu:
            "Say something to break the ice":
                mike.say "Hope you're not laughing when we're naked."
                anna.say "Sorry, I guess I'm more nervous than I thought."
                anna.say "Don't worry, it's not you, just doing this kind of thing."
            "Kiss her to break the ice":
                "I gently lean in to kiss her, stopping her giggles in their tracks."
                "Anna stiffens for a second, then relaxes, melting into the kiss."
                "She pulls away a few seconds later, her cheeks a little flushed."
        mike.say "Are we going too fast for you?"
        mike.say "If you want to slow down, just say so - I won't be mad."
        show anna normal
        "Anna looks away for a moment, then back to meet my eye."
        anna.say "It's just...it's been a long time since I dated..."
        anna.say "Well, since I dated a guy...or been with one."
        "I know all about her being bi-sexual, and it doesn't bother me in the least."
        "In fact, I've never been with a bi-sexual girl before, and so I'm feeling a little nervous as well."
        menu:
            "Try to sound confident":
                mike.say "Don't worry about it, Anna."
                mike.say "We can go as slow, or as fast as you like."
            "Try to sound sensitive":
                mike.say "Don't laugh at me, Anna..."
                mike.say "But I'm feeling a bit scared too."
        show anna blush
        "Anna nods and gives me a little smile, silently thanking me for my words."
        anna.say "It's not just that, [mike.name]"
        anna.say "I have to show you something before we go any further."
        "I nod, trying to be all woke and understanding."
        "But inside I'm afraid that she's going to show me something that'll freak me out or turn me off."
        "Anna returns my nod and quickly turns her back to me."
        show anna a close naked at top_to_bottom with dissolve
        "She yanks off her t-shirt and then pulls down the back of her jeans."
        "There, on the small of her back, is a tattoo which reads ANAL WHORE."
        show anna blush at bottom_to_top
        "All I could do was whistle and then chuckle."
        anna.say "You hate it, don't you?"
        mike.say "Nah, it's just so crazy that it knocked me for six!"
        anna.say "So you think I'm crazy too now?"
        mike.say "Not crazy like a psycho, crazy like a wild thing!"
        mike.say "Anna, I don't know what you're gonna show me next, but I want to find out!"
        hide anna
        show anna naked
        "Anna looks back at me over her shoulder, a weak smile growing on her face."
        "She seems reassured by my words."
        mike.say "So are you?"
        "Anna looks puzzled at the question."
        anna.say "Am I what?"
        mike.say "An anal whore?"
        show anna close happy
        "Anna's smile becomes wider, and much more wicked"
        anna.say "Would you like me to be your anal whore?"
        "I feel a geneuine twinge of delight at the way her eyes are sizing me up right now."
        "I realise that I've been let in on one of the most intimate secrets of what turns this girl on in the bedroom."
        "I nod."
        anna.say "Big talk, [mike.name]!"
        anna.say "If you want me to be your little anal whore, then you better show me how you're gonna make into one!"
        "She's taunting me now, wanting me to make good on my promises."
        "I step closer to her, reaching around to unbutton her jeans from behind."
        "I pull them down until they reach her ankles and then leave her standing in only her panties and bra."
        show anna a close naked at top_to_bottom
        "Leaning in close, I begin to massage her buttocks."
        "Anna moans a little at first, encouraging me to squeeze harder, which makes her moaning become louder in response."
        mike.say "Hello, little ass."
        mike.say "I'm going to have to fuck you now, quite hard."
        mike.say "I'm going to have to fuck you, because the little whore you belong to likes it rough."
        show anna a close naked happy at bottom_to_top
        "Anna twists round at this, eyes twinkling with anticipation after my talking dirty to her ass."
        "She takes me firmly by the hand as she kicks off her jeans, using the other to take off her underwear as she leads me quickly to her bed."
        "We struggle for a moment, as she tries to pull off the same clothes as me at the same time, but soon we're both naked and rolling on the unmade bed."
        anna.say "If that thing wants to stick itself in my ass, then it'll have to catch it first!"
    elif anna.sub >= 50:
        show anna
        "As I open the door into the bedroom and step inside, I turn to see that Anna's still standing on the threshold."
        "For a moment this throws me, and I can't help thinking that something's wrong."
        "Not only that, but it's somehow managed to completely escape my attention too."
        mike.say "What is it, Anna?"
        mike.say "What's up?"
        "By way of response, Anna glances down at the floor before looking up at me with a bashful expression on her face."
        anna.say "You didn't invite me in yet, [mike.name]..."
        "I stare at her for a good few seconds, until what she's actually saying fully sinks in."
        "Is she kidding me, or what?"
        mike.say "What was I thinking!"
        mike.say "Come on in, Anna..."
        show anna happy
        "I watch as she smiles broadly and strolls into the room, a look of disbelief still on my face."
        "Sure, she likes me to take the lead in our relationship, and I'm into that."
        "But is she turning into some kind of vampire now, needing permission to cross a threshold before she'll come in?"
        "I try to shake off the thought as I close the door behind her and nod in the direction of the bed."
        "The date's gone pretty well, and we've both had a really good time."
        "So I want to end the night on a high note too."
        "And as usual, Anna seems more than willing to bend herself to my will."
        "Especially seeing as we're now in the bedroom!"
        "She practically skips to the bed and starts to pull off her clothes."
        "But then she suddenly pauses and stares at me, looking like she's afraid of getting ahead of herself."
        "What does she think - that I'm seriously going to invite her back to my place and then get pissed that she's stripping off?"
        "I nod eagerly, trying to encourage her to continue with what she was doing, and beginning to undress at the same time."
        show anna a naked
        "Anna smiles, instantly reassured, and quickly finishes off the act of removing her clothes."
        show anna close at bottom_to_top with dissolve
        "But still she makes no move towards the bed, no effort to initiate anything between us."
        "The desire is definitely there in her eyes, and I'm sure she wants the same thing as I do right now."
        "Yet it looks like I'm going to have to be the one to take things in hand, or else we'll get nowhere fast."
    else:
        "I have to practically chase Anna in to the bedroom if I want to keep up to her as she darts through the door before me."
        "The exact details of what went down on our date and how it ended are already starting to be pushed out of my mind by thoughts of what lies ahead."
        "I can't remember if it went well or not, and likewise I have no idea if Anna's in this mood because she's happy with me or just plain drunk."
        "Either way, I'm not about to stop her and ask for a blow-by-blow reminder of how we got to this point."
        "Not when Anna grabs me by the wrist and drags me towards the bed, looking back over her shoulder at me with a mischievous grin."
        "The promise implied by that smile is enough for me, regardless of just where it came from exactly."
        "I offer no resistance, allowing myself to be pulled in Anna's wake all the way to within a few feet of the bed."
        show anna naked
        "Neither of us speaks a word as we begin to strip off, each helping the other at opportune moments."
        show anna close naked happy at bottom_to_top with dissolve
        "Once we're naked, Anna gives me another one of those irresistible smiles."
        "And then she stands on her tip-toes to be able to plant a long and very pleasant kiss on my lips."
        "When it's over, she cocks her head on one side, looking quizzical."
        anna.say "Well, [mike.name] - did you like that?"
        mike.say "Of...of course, Anna."
        mike.say "It was really something else!"
        anna.say "Good, because there's more where that came from."
        anna.say "If you come and get it!"
        "With that, she backs to the edge of the bed and climbs onto it still holding my eye."
        "I watch as Anna reaches the head of the bed and lays down to recline with her head on the pillows."
        "As if she needs to tempt me to follow her lead!"
        "I waste no time in clambering onto the bed after Anna, almost as though I have to catch her and hold onto her."
        "She makes no sign whatsoever of being about to evade my grasp, but still I feel the need to pin her down, just to be sure."
        "Anna giggles as I take hold of her, wriggling almost as eagerly into my arms as I embrace her."
        anna.say "Okay, [mike.name] - you can have it."
        anna.say "But there's one little problem..."
        "I look at her wide-eyed for a moment, worried that she's about to sink my hopes for ending the evening in a pleasant manner."
        mike.say "What is it, Anna?"
        anna.say "All of that good stuff I promised you?"
        anna.say "It's all hidden up here."
        "She looks down and points between her thighs."
        anna.say "So if you want it that bad, you have to dig for it!"
        "I shake my head at this, relieved that she's only joking around."
        mike.say "Don't you worry, Anna."
        mike.say "I have just the tool for the job, right here!"
    menu:
        "Cowgirl":
            call gal_anna_fuck_date_cowgirl
        "Missionary":
            call gal_anna_fuck_date_missionary
        "Doggy":
            call gal_anna_fuck_date_doggy
    $ renpy.end_replay()

label gal_anna_fuck_date_missionary:
    "Anna looks at me with naked anticipation in her eyes, and I know she's imagining what's coming next."
    "She's literally placed herself in my power and seems happy to wait and see what I choose to do with the her."
    "But now that I come to it - what am I going to do with her?"
    menu:
        "Fuck her ass":
            "Normally I might think twice before beating a path to a girl's ass at a moment like this."
            "But I think I know Anna well enough by now to be wise to most of those little quirks that she has in the bedroom."
            "Where most girls might need to be persuaded to take it that way, she needs no such convincing."
            show anna missionary dick
            "I watch Anna's reaction as she feels the head of my cock brush past the lips of her pussy and keep going."
            "Her face becomes a picture of excitement and anticipation, and she's already doing all she can to make herself open to me."
            hide anna
            show anna missionary
            anna.say "Oh, [mike.name], how ever did you know?"
            "She says with an amused irony in her voice, raising her eyebrows in mock surprise."
            anna.say "With this anal, you're really spoiling me!"
            "By then my cock is just starting to push its way into Anna's ass, persuading the muscles as it goes."
            "The feeling is incredible, as her body yields to me a little at a time."
            show anna missionary pleasure
            "And the experience is made all the more enjoyable by the way in which Anna's face betrays her own pleasure at the same time."
            "The amusement fades from her features, replaced with ever more intense arousal."
            "And she seems to melt almost into a state of oblivion just as her muscles do the same, allowing me to push all the way inside."
            "Anna doesn't speak another word from that moment on, as if she's unable to do anything but lay back and take it."
            "I feel the soft cushion of her breasts against my chest and the warmth of her thighs as she wraps them around me."
            "Instead of words, Anna now speaks through sighs and moans."
            "She clings on to me, pulling me in as close as possible and riding me for every moment that I'm inside of her."
            "From all of the details I'm providing of how much Anna's getting off on this, it might sound like she's the only one that is."
            "But believe me, that's not the case at all!"
            "There's nothing worse than anal when the girl's not into it, and nothing quite as good when she is!"
            "The tightness of Anna's ass feels incredible around my cock."
            "And she seems to have an endless appetite for it pushing ever further up her."
            "I honestly wonder how far I could end up going if my cock kept growing to match her desire for it."
            "But as bottomless as Anna's need for me to be deep in her ass might be, I can't go on forever."
            "The way her muscles are squeezing the shaft means that I can't hold back from cuming any longer."
            menu:
                "Pull out":
                    show anna missionary dick
                    "As I go to pull myself out of Anna's ass, I almost expect her to hold me in there and not let me go."
                    "But I manage to free my cock as gently as possible, seeing the look of disappointment on her face as I do so."
                    show anna missionary dick cum cumshot
                    "Her mood picks up a couple of seconds later, when my bobbing cock shoots its load across her belly and then over her breasts."
                    show anna missionary dick cum body
                    anna.say "Eww - [mike.name]!"
                    anna.say "You dirty boy!"
                    "Anna smiles up at me, the happiness she's feeling more than a little infectious."
                "Cum inside":
                    "I can't think of any good reason to stop what I'm doing right now."
                    show anna missionary cum inside
                    "And so I push on until the very moment that I finally cum."
                    show anna missionary ahegao
                    "Anna clings to me the whole time, riding me to the very last."
                    "We stay like that, as my manhood dwindles back down and slips slowly out of her once more."
        "Fuck her pussy":
            menu:
                "Use protection":
                    mike.say "But you just hold on while I put the safety on it first!"
                    "Anna giggles again as I fumble blindly for the condoms on the bedside table, not wanting to take my eyes off of her."
                    "I slide the condom on hastily, not wanting to wait a second longer than necessary."
                    $ CONDOM = True
                "Do not use protection":
                    mike.say "It's fully-charged and ready to go!"
                    $ CONDOM = False
            "I pull Anna closer to me, making sure that she can feel just how much of an effect she's having on me down there already."
            show anna missionary dick
            "She starts to giggle and twist as the head of my cock brushes against the inside of her thighs, trying to sneak closer the whole time."
            "I know just how much of an appetite Anna has for anal, and I have every intention of making for her ass."
            "But on the way there, something happens to divert me and make sure that she won't be getting that particular fetish indulged tonight."
            "I don't know if I misjudge the exact angle of my approach, or Anna just happens to move at precisely the wrong moment."
            "Either way, the head of my cock presses against the lips of her pussy and with the right amount of pressure too."
            "As she's already more than a little slick down there and rather excited, there's little to keep the inevitable from happening."
            hide anna
            show anna missionary pain
            "Before I know where I am, my cock has slipped inside of Anna, and I'm already sliding all the way up to my balls in her."
            "She cries out in surprise, but not disappointment, writhing on the bed beneath me."
            "Somehow the thought that she's been taken so quickly and without warning makes me want her this way all the more."
            "And before she can even think of objecting, I begin to quicken my pace, thrusting in and out of her with ever more enthusiasm."
            "While Anna might be more than partial to taking it up the ass, she's not adverse to being fucked in the pussy by any means."
            "So it doesn't take long for her to feel the same kind of sensations that I'm feeling right now."
            "I sense Anna surrendering to my attentions, allowing her weight to fall back onto the pillows behind her."
            "And this only makes me redouble my efforts, pressing down on her and using all of my own weight to add to what she's feeling."
            show anna missionary pleasure
            "Anna's cries of surprise are soon replaced with a low and quiet moan of pleasure."
            "She makes no effort to move as much as a single muscle, simply allowing me to have my way with her."
            "Now that I'm laid atop of her body, I can feel her large breasts pressing against my chest."
            "In the same way, her thighs are under my own legs, soft and yielding."
            "She's so comfortable to lay on, and almost as passive as a doll right now."
            "And yet my cock is still thrusting in and out of her with enough urgency to make me sweat profusely."
            "But no matter what I have to give, Anna's body simply soaks it up like a sponge."
            "At this stage, I honestly don't know if she's given herself up to me, or else has fallen into a stupor."
            "I guess that, in the heat of the moment, it hardly matters all that much."
            "And yet, even with so much desire for her and so much to give, I can't go on like this forever..."
            menu:
                "Cum inside" if CONDOM:
                    "I guess it's lucky for Anna that I remembered to wear protection."
                    "As out of it as she is right now, I doubt she could object to be cuming inside of her if she tried."
                    "So I keep on pushing into her until the very last moment possible, using the momentum of my own orgasm to push towards her own."
                    "Anna makes a keening, animal sound as she's tipped over and into a climax."
                    "But still she makes no effort to move, staying laid still, as if her bones had turned to jelly."
                    "As soon as I'm done, I crawl off of Anna and collapse at her side."
                "Pull out" if not CONDOM:
                    "With Anna so clearly out of it right now, it falls to me to make sure there are no accidents."
                    show anna missionary dick
                    "At the last moment I can safely manage it, I pull out of her pussy and lose myself over her belly and breasts."
                    show anna missionary cum cumshot
                    "The only thing that tells me Anna's aware of me doing so is a long, disappoited sigh she lets out as I do so."
                    show anna missionary cum body
                    "But for all that she sounds deflated, I'm sure she'd rather that than ending up pregnant!"
                    "As soon as I'm done, I crawl off of Anna and collapse at her side."
                "Cum inside" if not CONDOM and anna.flags.pill and not anna.is_visibly_pregnant:
                    anna.say "Don't...stop...pill..."
                    "Each of the words Anna manages to blurt out come in time with me pushing into her as I'm about to cum."
                    "In my haste to fuck her as hard as possible, I'd clean forgotten that she was actually on the Pill!"
                    show anna missionary cum inside
                    "As it is, I don't have time to do or say anything in response, as I lose myself and fill her a moment later."
                    "Anna takes all that I have to give and can only moan from that point on."
                    "As soon as I'm done, I crawl off of Anna and collapse at her side."
                "Cum inside" if not CONDOM and anna.is_visibly_pregnant:
                    "I hardly need reminding of the fact that there's no danger to shooting my load inside of Anna right now."
                    "After all, I am practically leaning on the curve of her rather pregnant belly."
                    "If she in any way resembles a beached whale right now, then it's a particularly sexy species of aquatic mammal!"
                    show anna missionary cum inside
                    "Anna makes no visible sign of objection as I lose myself inside of her."
                    "Instead she remains where she is, panting and moaning softly."
                    "As soon as I'm done, I crawl off of Anna and collapse at her side."
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love < 180 and anna.sub >= 75:
                    "I should really drag my cock out of Anna, before I cum inside of her."
                    "But what would she actually do if I just chose to keep on going and not bother to warn her?"
                    "After all, she's been happy for me to make all of the decisions up to this point."
                    "Why not this one too?"
                    "By now I've used up too much time thinking about it to be able to pull out anyway."
                    show anna missionary cum inside
                    "And so I can only hold on tightly as I fill Anna with one final thrust."
                    show anna missionary scared
                    "As she realises what's just happened, she lowers her head into the pillows, shaking it in disbelief."
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love < 180 and anna.sub < 75:
                    "Knowing just how out of it Anna is right now, I push on beyond the point of no return."
                    "By now I couldn't pull out in time even if I wanted to!"
                    show anna missionary cum inside
                    "As I lose myself inside of her, Anna takes it in much the same way she has what came before."
                    show anna missionary ahegao
                    "She moans and sighs in an appreciative manner, but as I finish off and finally pull out of her, the noises she's making begin to change."
                    show anna missionary scared
                    "There are words discernable now, even as she turns away from me, keeping me form seeing the expression on her face."
                    anna.say "What...what have you done..."
                    anna.say "You fucking asshole..."
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love >= 180:
                    "As out of it as Anna is right now, I'm not much better myself."
                    "In fact, I'm so caught up in the moment that I don't notice how close I am to actually cuming."
                    show anna missionary cum inside
                    "This means that when the time comes, I just keep right on thrusting into her with all of my remaining strength."
                    show anna missionary dazed
                    "It's only afterwards, when I've filled her and begin to slide off that the truth dawns on me."
                    "Any second I expect Anna to wake up to what's happened too and get seriously freaked out."
                    show anna missionary pleasure
                    "And yet instead she smiles up at me, glowing with what can only be described as happiness."
                    "Sure, I'm relieved not to be in the firing line of her anger."
                    "But why in the hell is she so elated to have had me cum in her like that?"
    return

label gal_anna_fuck_date_doggy:
    show anna a naked
    mike.say "You know what, Anna - I've been eyeing up your ass all night long."
    mike.say "So why don't you hop up on the bed and let me have a good look at it, huh?"
    anna.say "Okay, [mike.name], just watch me!"
    "Anna practically beams at me as she hurries to carry out my instructions."
    "Who knows, maybe being the one giving the orders and being obeyed has its advantages?"
    "Once she's knelt on the bed with her back to me, Anna glances over her shoulder with a nervous grin."
    "I wasn't just saying all of that stuff about her ass to get things moving."
    "She really does look phenomenal as she's standing there in front of me."
    "By now I'm no longer worrying about being the one in charge."
    "As I know what I want to do to Anna, and I also have a pretty good idea of how I want to do it to her too."
    "Climbing up onto the bed behind her, I push Anna down so that she's on all fours before me."
    "She offers no resistance whatsoever, and her breathing audibly quickens as she feels me touching her for the first time tonight."
    "Pressing my groin hard against Anna's buttocks, I put my hands on her thighs and pull her back onto me."
    "My reward is a sudden gasp of surprise and an appreciative shiver spreading through her entire body."
    "It seems like Anna is more than ready to take whatever I happen to have in mind for her."
    "If I can decide just what that's going to be..."
    menu:
        "Fuck her ass":
            show anna doggy dick
            "Let's just say that I know what the lady loves, and I'm quite partial to a little bit of it myself."
            "Taking Anna up the ass has become almost the natural choice in the time that we've been together."
            "Her deep love of equally deep anal seems to have rubbed off on me too."
            "And I like to think that all of the experience I've gotten at it has improved my game in that area by some way."
            "So it's hardly surprising that Anna shows no sign of shock as I part her buttocks in preparation."
            "Indeed, her breathing quickens in anticipation as I push the tip of my cock into her exposed anus."
            "And if I'm well-practiced in the art of giving it up the ass, Anna's more so when it comes to actually taking it."
            hide anna
            show anna doggy pain
            "Her experienced sphincter almost quivers as I push in further still, offering a token show of resistance."
            "But there's no shoving match involved in the act, and Anna's ass yields slowly and smoothly to being penetrated."
            show anna doggy pleasure
            anna.say "Oh, [mike.name]..."
            anna.say "Don't stop, please!"
            anna.say "I just love it when you're inside of my ass!"
            "These words come between grateful gasps and moans, all of which only add to the pleasure of what I'm doing right now."
            "While Anna's ass is well-used to being fucked, her muscles are still tight and strong enough to grip my cock like a fist."
            "It feels like the best combination of sex and a hand-job all at once."
            "But with the person giving it getting off as much as the one getting it."
            "And it's not just the feeling of actually being inside of Anna's ass that's making me hot, either."
            "The harder I pound her, the more her body moves in sympathy, her heavy breasts swaying in time."
            "Seeing her naked form animated by passion in such a way would be enough to make me lose it without even laying a finger on her."
            "For all of her need to be almost lead by the hand, Anna seems to have more than enough appetite for all I can give her."
            "Soon enough I can feel my own stamina begin to wane, while she shows no sign of tiring whatsoever."
            "Sure, her position looks less energetic than mine, but it's not as passive as it seems at first sight."
            "But if she's going to put me to shame with her superior reserves of stamina, then I'm determined to go out with a bang."
            "Summoning the last of my own reserves, I thrust myself into Anna's ass with renewed determination."
            "And while she absorbs all that I can give her, Anna still begins to moan loudly as the sensation of it all threatens to overwhelm her."
            menu:
                "Cum inside":
                    "From the sounds that Anna's making, even while her head is buried in the pillows, I know she's not about to speak up."
                    "And I'm so much into the stride of it by now that all I want to do is go right on ploughing her ass."
                    "So I do just that, and keep on thrusting into her until the very last possible moment."
                    show anna doggy cum inside
                    "I have no way of knowing if she feels any difference between the thrust on which I cum and the one before it."
                    show anna doggy ahegao
                    "But maybe she can feel me shooting my load and filling her back-passage a moment later."
                    "Now utterly spent, I can't keep going and so begin to slow my pace as I sag forwards with exhaustion."
                    "I fall back onto my own ass soon afterwards, dragging my now slack cock out from between Anna's buttocks as I go."
                    "It leaves a string of semen that turns into a drip from the tip and a stream running down the inside of her thigh."
                "Pul out":
                    show anna doggy dick
                    "On whim, I turn all of my energies to pulling my cock out of Anna's ass the very moment before I actually cum."
                    "She moans and whimpers at the sensation of this, her anus showing a similar reaction as it quivers now that it's empty."
                    show anna doggy dick cum cumshot
                    "Without warning, I cum and shower the same part of her body with drops of semen that make her jump and twitch."
                    show anna doggy dick cum back
                    "My cum also spatters across Anna's back, buttocks and thighs, running down her and towards the bed below."
                    "I can sense that she's disappointed by the fact that I didn't care to stay inside of her while I came."
                    "But the thrill that I get from marking Anna in this way keeps me from feeling too bad about her hurt feelings."
                    "It's as though I've made a statement that she's mine, and mine alone!"
        "Fuck her pussy":
            menu:
                "Uses protection":
                    "As willing and suggestible as she is, that's no reason not to be careful while I have my fun with Anna."
                    "So I pause for a moment to pick up a condom from the bedside table and pull it on before going any further."
                    "Looking back over her shoulder, Anna sees what's keeping me, and makes no attempt to object to the delay."
                    $ CONDOM = True
                "Do not use protection":
                    "I'm sure a less suggestible and easily lead girl would have stopped me dead in my tracks without a condom."
                    "But with Anna, there's no such problem, as she seems happy to leave any responsibility in my hands alone."
                    "Eager to take full advantage of her being so easy, I don't hesitate to leap straight onto her."
                    $ CONDOM = False
            "I know full well just how much Anna's addicted to taking it up the ass."
            "And I should do, the sheer number of times I've indulged her in that little fetish of hers."
            "But as much fun as ploughing Anna's back passage undoubtedly is, I'm not inclined to be so kind tonight."
            "If she's not going to speak up for what she wants, then she doesn't get a say in what gets done to her either!"
            "So taking a firm grip on Anna's rounded little haunches, I pull her firmly backwards and onto my cock."
            "The angle is just right, as I feel the token resistance of her pussy's lips against the head a moment later."
            show anna doggy pain
            "Anna yelps in surprise, but this only serves to turn me on all the more."
            "As much as she might want it up the ass, her pussy has a similarly one-tracked mind too."
            "And all it wants is to have a cock shoved inside of it, and as soon as possible!"
            "Within mere moments, all resistance gives way, and I feel myself sink slowly into her."
            mike.say "Just wanted to remind you that your pussy's there, Anna."
            mike.say "I don't like to think of it getting rusty from lack of use!"
            "Anna's quaking by now, as the length of my cock is finally all of the way in her."
            "It feels so good to be fucking her this way, and it's made all the better by knowing she wanted it another."
            "I don't waste time in building up slowly now that I'm in, and begin moving swiftly almost straight away."
            "And the way that Anna angles her backside towards me, almost thrusting in my direction, shows how much it's affecting her."
            show anna doggy pleasure
            anna.say "Ahh...fuck..."
            anna.say "Yes...please..."
            anna.say "That feels...so...so good!"
            "Hearing Anna beg for more, knowing she prefers it up the ass, turns me on even more."
            "I don't know if Anna says another word before it's all over."
            "Because all I can hear is the sound of my thighs slapping against her buttocks as I pound away at her."
            "With the noises of our bodies and the meaningless sounds emerging from Anna's lips as a backdrop, I can feel myself building to a climax."
            "I don't know whether or not she's as close as I am right now."
            "But if she's not, then I can't hope to wait for Anna to catch me up!"
            menu:
                "Cum inside" if CONDOM:
                    "It's at times like this that I'm glad to be a cautious guy."
                    "Sure, leaping on Anna without protection would have won me a couple more seconds of fun."
                    "But by now I'd have been either struggling to whip my dick out of her in time or in danger of knocking her up!"
                    "Instead I can just keep right on going until the very moment that I lose it inside of her."
                    "By the time I'm done, the only things keeping Anna upright are the pillows her face is buried in."
                    "Well, that and the fact that my cock is still holding her ass in the air too!"
                "Pull out" if not CONDOM:
                    "This is usually the point where I'd be forgetting that I've not bothered to use a condom, with hilarious consequences."
                    "But the simple fact that it's a novelty to be fucking Anna in the pussy means that I'm totally aware of what's going on."
                    "It feels so good that there's the obvious urge to keep on going until the final moment or beyond."
                    show anna doggy dick
                    "But I steel myself and pull out just in time to lose myself over Anna's quivering ass instead."
                    show anna doggy cum cumshot
                    "She yelps at the feeling of my cock being suddenly whipped out of her, and then again as she's showered in semen."
                    show anna doggy cum ass
                    "It spatters over her buttocks and runs down the back of her thighs as the sound of our panting fills the room."
                "Cum inside" if not CONDOM and anna.flags.pill and not anna.is_visibly_pregnant:
                    anna.say "Don't stop..."
                    anna.say "It's okay...I'm..."
                    anna.say "On the...pill...remember!"
                    "I've never been so glad to hear those words as I am right now."
                    "I'd kiss Anna - if I wasn't already balls deep inside of her!"
                    show anna doggy cum inside
                    "I just keep right on going until the very moment that I lose it inside of her."
                    "By the time I'm done, the only things keeping Anna upright are the pillows her face is buried in."
                    "Well, that and the fact that my cock is still holding her ass in the air too!"
                "Cum inside" if not CONDOM and anna.is_visibly_pregnant:
                    "It'd be hard not to notice the size of Anna's swollen belly, or feel its weight as I go at her."
                    "Along with her heavy breasts, it brushes the bedclothes as she kneels on all fours in front of me."
                    "But what it means right now is that I don't have to worry about being inside of her when I cum."
                    show anna doggy cum inside
                    "I just keep right on going until the very moment that I lose it inside of her."
                    "By the time I'm done, the only things keeping Anna upright are the pillows her face is buried in."
                    "Well, that and the fact that my cock is still holding her ass in the air too!"
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love < 180 and anna.sub >= 75:
                    "I should really drag my cock out of Anna, before I cum inside of her."
                    "But what would she actually do if I just chose to keep on going and not bother to warn her?"
                    "After all, she's been happy for me to make all of the decisions up to this point."
                    "Why not this one too?"
                    "By now I've used up too much time thinking about it to be able to pull out anyway."
                    show anna doggy cum inside
                    "And so I can only hold on tightly as I fill Anna with one final thrust."
                    "As she realises what's just happened, she lowers her face into the pillows, shaking her head in disbelief."
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love < 180 and anna.sub < 75:
                    "I should have pulled out of Anna by now, but I'm so lost in the moment that I forget completely."
                    "Anna too seems to have forgotten that I'm not wearing protection, and makes no protest herself."
                    "Well, either that or she's totally given up any kind of responsiblity and left me in charge!"
                    show anna doggy cum inside
                    "In the end, the result is the same - I lose myself as deep into Anna as I can possibly get."
                    "She moans and writhes from the pleasure of the sensation, but then her cries slowly fall silent."
                    anna.say "Erm...[mike.name]...did you just?"
                    anna.say "Oops!"
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love >= 180:
                    "I make to pull my cock out of Anna's pussy before it's too late."
                    "But she instantly wriggles her ass backwards, trying to push it back in again."
                    anna.say "Uh...no...don't..."
                    mike.say "Anna - what are you..."
                    show anna doggy cum inside ahegao
                    "By then it's already too late, and I can feel myself cuming."
                    "I grab hold of Anna, meaning that I fill her with my cock almost all of the way up inside of her."
                    "And the whole time, she rides it eagerly, making appreciative noises between panting breaths."
                    "She seems pleased with the way things ended, but I don't know if I share her feelings on the matter myself..."
    return

label gal_anna_fuck_date_cowgirl:
    "She turns her back on me, taunting my painfully aroused cock with her ass."
    "I try to pounce on her, but she's too fast and I only manage to grab hold of her with one hand."
    "We roll on the bed until we come up with her on top, my cock just inches from all the possibilties of her ass and vagina."
    menu:
        "Fuck her ass":
            hide anna
            show anna cowgirl b anal
            "Anna lives up to her tattoo, wasting no time in angling herself so that my cock is rubbing against her buttocks and then pressing herself down suddenly."
            "There's no pause or hesitation as I slip inside of her ass, telling me that she's done this before and knows how to handle it."
            show anna cowgirl a anal
            anna.say "Well hello, it looks like you caught me."
            "Even though her ass is spreading to take me in, her muscles are squeezing me tighter all the time."
            anna.say "Now I want you to make your little whore feel sore down there for a week!"
            show anna cowgirl b anal
            "She's riding me like a woman possessed now, the shy girl that let me follow her to her bedroom nowhere to be seen."
            "I can't help but believe that she's not been with a man for a long time, as having me inside of her seems to have awoken something that's taking over."
            "Whenever I can spare a hand from trying to hold on, I reach up and caress her breasts as they're hanging above me."
            mike.say "If I ever want to kill myself, Anna, promise you'll smother me with these things!"
            "She giggles frantically, and I realise that it must be a novelty to be fucking someone without breasts of their own, who finds her's so desirable."
            anna.say "Death by anal whore...that'd look so cool on your tombstone!"
            "She's panting by now, and I can sense that I'm soon going to cum."
            "It'd be nice to lie here and let her ride me to the end, but I want to change the balance, to be the one on top at the end."
            "My pace quickens, and soon she's almost yelping in time with my thrusts, arching her back in sympathy."
            show anna cowgirl cum anal
            "Finally she wraps her legs around my waist and cries out as I climax inside of her, the waves of her own orgasm already taking hold."
            "I stay inside of her as she gives in and cums, enjoying the sensation of it making her twitch and twinge."
            mike.say "Worth the wait, to have a real cock back inside of you?"
            anna.say "Mmm...more like a magic wand...one that turns me into a little anal whore!"
        "Fuck her pussy":
            menu:
                "Use protection":
                    "I see a few condoms on the bedside dresser and snatch one when I'm in range."
                    "Anna watches me intently as I roll onto my back and slide the condom down over my now very erect cock."
                    "It's hard to concentrate, as she's watching me like a hungry animal, waiting for the right moment to pounce."
                    $ CONDOM = True
                    hide anna
                    show anna cowgirl vaginal condom
                "Fuck her raw":
                    "I roll slightly onto my back, and my very erect cock pulls the sheets with it like a tentpole."
                    "Anna watches my cock, and not me, eyeing it up like it's all she cares about in the world right now."
                    "I can't shake the feeling that she's already imagining how it'll feel once it's inside of her."
                    $ CONDOM = False
                    hide anna
                    show anna cowgirl vaginal
            "Anna throws me a curve ball by angling herself forward so that my cock rubs against her clit and then beigns to push inside."
            "She feels tight and it seems like an age as she sinks down onto me, but that only makes it all the more incredible, almost like it's her first time."
            mike.say "Anna...I...I thought you wanted it in your ass!"
            anna.say "Ahh, fuck...it's been so long, since I had a real cock inside of me...couldn't help myself."
            "She's squeezing me so tight already, and knowing she's so desperate for my cock just makes it more intense."
            menu:
                "Finger her ass":
                    show anna cowgirl a finger
                    mike.say "No reason for me to let you miss out on what you love."
                    "I slide my fingers between her legs, using the slickness of her own skin to slip two digits up her ass."
                    "Anna moans as she's penetrated from two different angles, moving in either direction only making the sensation of both more intense."
                "Use anal beads":
                    show anna cowgirl a beads
                    mike.say "Oh fuck, Anna...that's amazing...but what about your ass?"
                    "She smiles wickedly, clearly enjoying being in control."
                    anna.say "I already thought ahead...give me your hand."
                    "She guides one of my hands under her, where I can feel something hanging below her ass, it feels like anal beads, she must have found them in the drawer..."
                    "Anna's smile turns into a grin, and she nods as I take hold and pull."
                    anna.say "Oh shit, [mike.name]...oh yes...pull my cord, pull this little whore's cord right out of her ass!"
            show anna cowgirl b
            "She's riding me like a woman possessed now, the shy girl that let me follow her to her bedroom nowhere to be seen."
            "I can't help but believe that she's not been with a man for a long time, as having me inside of her seems to have awoken something that's taking over."
            "Whenever I can spare a hand from trying to hold on, I reach up and caress her breasts as they're hanging above me."
            mike.say "If I ever want to kill myself, Anna, promise you'll smother me with these things!"
            "She giggles frantically, and I realise that it must be a novelty to be fucking someone without breasts of their own, who finds her's so desirable."
            anna.say "Death by anal whore...that'd look so cool on your tombstone!"
            "She's panting by now, and I can sense that I'm soon going to cum."
            "It'd be nice to lie here and let her ride me to the end, but I want to change the balance, to be the one on top at the end."
            "My pace quickens, and soon she's almost yelping in time with my thrusts, arching her back in sympathy."
            menu:
                "Cum inside" if CONDOM:
                    "It's at times like this that I'm glad to be a cautious guy."
                    "Sure, leaping on Anna without protection would have won me a couple more seconds of fun."
                    "But by now I'd have been either struggling to whip my dick out of her in time or in danger of knocking her up!"
                    show anna cowgirl cum vaginal
                    "Instead I can just keep right on going until the very moment that I lose it inside of her."
                "Pull out" if not CONDOM and True:
                    "This is usually the point where I'd be forgetting that I've not bothered to use a condom, with hilarious consequences."
                    "But the simple fact that it's a novelty to be fucking Anna in the pussy means that I'm totally aware of what's going on."
                    "It feels so good that there's the obvious urge to keep on going until the final moment or beyond."
                    show anna cowgirl out
                    "But I steel myself and pull out just in time to lose myself over Anna's back instead."
                    show anna cowgirl cum
                    "She yelps at the feeling of my cock being suddenly whipped out of her, and then again as she's showered in semen."
                    "It spatters over her buttocks and runs down the back of her thighs as the sound of our panting fills the room."
                "Cum inside" if not CONDOM and anna.flags.pill and not anna.is_visibly_pregnant:
                    anna.say "Don't stop..."
                    anna.say "It's okay...I'm..."
                    anna.say "On the...pill...remember!"
                    "I've never been so glad to hear those words as I am right now."
                    "I'd kiss Anna - if I wasn't already balls deep inside of her!"
                    show anna cowgirl cum vaginal
                    "I just keep right on going until the very moment that I lose it inside of her."
                "Cum inside" if not CONDOM and anna.is_visibly_pregnant:
                    "It'd be hard not to notice the size of Anna's swollen belly, or feel its weight as I go at her."
                    "Along with her heavy breasts, it jumps up and down as she bounce on my cock."
                    "But what it means right now is that I don't have to worry about being inside of her when I cum."
                    show anna cowgirl cum vaginal
                    "I just keep right on going until the very moment that I lose it inside of her."
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love < 180 and anna.sub >= 75:
                    "I should really drag my cock out of Anna, before I cum inside of her."
                    "But what would she actually do if I just chose to keep on going and not bother to warn her?"
                    "After all, she's been happy for me to make all of the decisions up to this point."
                    "Why not this one too?"
                    "By now I've used up too much time thinking about it to be able to pull out anyway."
                    show anna cowgirl cum vaginal
                    "And so I can only hold on tightly as I fill Anna with one final thrust."
                    "As she realises what's just happened, she lowers her face over my shoulder, shaking her head in disbelief."
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love < 180 and anna.sub < 75:
                    "Anna's out of it right now, and so am I."
                    "This means that neither of us realise we've gone beyond the point of no return."
                    "By now I couldn't pull out in time even if I remembered to!"
                    show anna cowgirl cum vaginal
                    "As I lose myself inside of her, Anna takes it in much the same way she has what came before."
                    "She moans and sighs in an appreciative manner, but as I finish off and finally pull out of her, the noises she's making begin to change."
                    "There are words discernable now, even as she turns away from me, keeping me form seeing the expression on her face."
                    anna.say "What...what have we done..."
                    anna.say "Oh shit...what if I get pregnant from this?!?"
                "Cum inside" if not CONDOM and not anna.flags.pill and not anna.is_visibly_pregnant and anna.love >= 180:
                    "I make to pull my cock out of Anna's pussy before it's too late."
                    "But she instantly wriggles her ass downwards, trying to push it back in again."
                    anna.say "Uh...no...don't..."
                    mike.say "Anna - what are you..."
                    show anna cowgirl cum vaginal
                    "By then it's already too late, and I can feel myself cuming."
                    "I grab hold of Anna, meaning that I fill her with my cock almost all of the way up inside of her."
                    "And the whole time, she rides it eagerly, making appreciative noises between panting breaths."
                    "She seems pleased with the way things ended, but I don't know if I share her feelings on the matter myself..."
    hide anna cowgirl
    return

label gal_audrey_fuck_date:
    call gallery_anonymous50000_setup_hero

    call gal_setup_audrey

    $ game.room = "livingroom"
    scene bg livingroom

    show audrey
    "As soon as the door is closed I pick Audrey up and she wraps her legs around my waist as I kiss her heavily."
    menu:
        "Lay her on the couch":
            "I quickly take her over to the couch and lay her down."
            "I climb on top of her and start to kiss her deeper and leave bite marks on her neck."
            "Suddenly she puts put hands on my chest to stop me."
            audrey.say "This is a little bit to open for me... What if your roommates come home?"
            "I sigh."
            "She's right."
            "If one of the girls walk it we will have to stop and it will ruin the night."
            mike.say "Okay, we can go to my room."
            "I lean down and start to kiss he again."
            "After she has her arms and legs wrapped around me a carry her to the bedroom."
        "Go to the bedroom.":
            "I press my tongue into her mouth and she runs her fingers through my hair trying to make the kiss even deeper."
            "Hardly being able to see what I am doing I carry her to my bedroom almost falling into the wall once."
    "Luckily my door wasn’t locked and we go right in, pausing long enough for me to lock it behind us so we won’t be interrupted."
    "I carry her to the bed and lay her down as we continue to make out."
    "I lose track of anything else around me when suddenly she pulls away for air."
    mike.say "Take your clothes off"
    show audrey underwear
    "Audrey gets up and submissivly comply to my order."
    show audrey naked
    mike.say "You look amazing."
    show audrey naked blush
    "I see Audrey smile."
    audrey.say "Thanks babe. Does it make you wanta do anything?"
    show audrey naked
    "I nod quickly as she walked back over to be and kneel on the bed."
    audrey.say "Why do you still have so many clothes on? This is looking rather one-sided here."
    mike.say "Oh... right. Why don’t you help me out of some of these?"
    "She smirks and comes closer."
    "She put her hands on my hips and then slowly slide her hands up my shirt until was lifting it up and over my head."
    "She looks over my abs and trails her finger down them."
    audrey.say "The gyms done you some good, babe."
    "The compliment makes me even more eager to get started again."
    "I grab her again and push her back down on the bed."
    "I start nibbling her ear again as she feels for my zipper to undo my pants."
    "As soon as she has succeeded on getting them undone I help her slip them down and off my legs."
    menu:
        "Grind on her":
            "I grind against her slowly at first and then rougher as the kissing gets hotter."
        "Don’t Grind":
            "I continue the kiss but don’t do anything else yet because I am unsure of myself again."
            audrey.say "Do something already!"
    "She bucks her hips up into mine and whispers..."
    audrey.say "What are you waiting for, fuck me you idiot."
    "I look her in the eyes and she seems to be daring me to do it as she lets her legs fall open slowly to either side."
    menu:
        "Use a condom":
            $ CONDOM = True
        "Do it raw":
            $ CONDOM = False
    menu:
        "X-ray":
            $ xray = True
        "No X-ray":
            $ xray = False
    hide audrey
    show audrey spoon penis_b
    "I push her on the bed and slide behind her, my hand caressing her tits."
    show audrey spoon fuck
    "I shove in all the way without warning and she lets out a scream."
    "Finally I thought, I’m what is making her scream."
    "Just like I wanted to on the rollercoaster."
    "I pull out and push back in more gently, realizing how tight she is and trying to find a pace that won’t make me lose it embarrassingly fast."
    "In this position I was able to hit deeper and thrust hard, her hand started rubbing her clit."
    "I can’t help myself though and a few times I buck my hips up wanting to help make friction between us."
    "Suddenly a thought comes to me..."
    show audrey spoon fuck choke
    "My hand goes up from her right tit to her neck and I start choking her."
    "Her breathing start getting heavier and he moaning stronger as I shut down her air pipe."
    "When I release my grip a little she manages to let her voice out."
    audrey.say "More, please be rougher, be brutal..."
    "After that my hand goes back to her neck preventing her from talking and I start slamming myself in her pussy harder."
    "It isn’t long and I feel a pressure building up inside me."
    "We both start panting hard and I can’t seem to make my thrusts fast enough."
    "Just when I think I am about to cum I turn her back around so I can see her face when she does."
    if xray:
        show audrey spoon fuck choke xray
    "I wait as long as I can, and the moment I she cries out in bliss and I feel her walls tighten around me it was all I could take."
    if not CONDOM:
        menu:
            "Cum inside":
                hide audrey
                if xray:
                    show audrey spoon fuck choke xray cum
                else:
                    show audrey spoon fuck creampie_a ahegao
                audrey.say "Yes, fill me up, I am yours... [mike.name]!"
                show audrey spoon penis_b normal
            "Pull out":
                hide audrey
                show audrey spoon penis_a cumshot ahegao
                audrey.say "Yes, mark me, I am yours... [mike.name]!"
                hide audrey
                show audrey spoon penis_b cum_a cum_b normal
    else:
        hide audrey
        show audrey spoon fuck creampie_a ahegao
        audrey.say "Yes, That's soooo good... [mike.name]!"
        show audrey spoon penis_b normal
    "I pant to catch my breath."
    mike.say "I think that was the most powerful orgasm I have ever had."
    audrey.say "Me... to. Me to."
    $ renpy.end_replay()

label gal_audrey_event_05:
    call gallery_anonymous50000_setup_hero

    call gal_setup_audrey

    $ game.room = "restaurant"
    scene bg restaurant

    show audrey eat
    "Even though I am dressed in a fancy suit that I would normally be uncomfortable in, I don’t even notice it as I look toward Audrey."
    "With it being a friday evening, the lighting lowered, and it nice and warm in the restaurant, this date is much more cozy than I expected it to be."
    "I expected it to be stuffy and boring since she insisted on a classy restaurant."
    "I can’t help but smile as I watch her reading the dessert menu in her stunning black dress that fits her so well."
    "I’m imagining her stripped out of it though, laid out on my couch in front of a fireplace as we make love when she glances up and catches me looking."
    audrey.say "What are you thinking?"
    mike.say "I’m imagining what I want to do to you later."
    show audrey eat handjob
    "She gives me a mischievous look and scoots her chair closer to mine."
    "At first she lays her head on my shoulder and raises her hand on my leg."
    "I don’t even care or think about her getting makeup on my shirt."
    "I just enjoy her being closer to me and lean my head on top of hers closing my eyes when I suddenly feel her hand sliding up my leg under the table."
    show audrey eat handjob transparent awkward dick
    "My eyes fly open and I straighten back up in surprise as her hand wraps around my dick and pull it out of my pants."
    mike.say "Audrey, what are you doing?"
    audrey.say "What do you think I am doing?"
    mike.say "This is supposed to be a special night."
    audrey.say "Oh don’t worry, it will be."
    "She starts to rub me off and I fight with myself about whether I should let her do it or not."
    "I can’t find a reason to make her stop as it starts feeling good, better than good, so I don’t say anything and causally move to give her more access to my crotch."
    "I try to not let it show on my face what she is doing, and have to act like I am clearing my throat to hide a moan."
    "Luckily everyone else is so into their partner no one notices us and our activities."
    mike.say "Ohhh… Audrey… Mmm. You’re… you’re so… gooood to me."
    "It is a struggle to form words as she picks up the place and I have to grip onto my knee with one hand and the table cloth with the other."
    "It gets increasingly hard to keep my breathing in control and I want so badly for her hand to be rubbing off my bare cock but we can’t do that here."
    "It will have to wait for later."
    show audrey eat kiss solid
    "She leans forward and kisses my lips slowly, then gives it a little bite and I start to lose focus."
    "She starts to pay special attention to the tip the best she can through my pants and a small moan escapes my lips."
    "I don’t care at this point if anyone hears but I hear her laugh."
    audrey.say "Does that feel good, [mike.name]?"
    "I give her a look because I don’t trust myself to form words right at that moment."
    show audrey eat handjob transparent dick
    "Just then the waiter comes with our food and I panic a little and expect her to let go, but she doesn’t stop."
    "She keeps rubbing me off while talking casually to the waiter and I start to sweat."
    "It is all I can do to not give it away, and Audrey is expertly managing to make it look like we are just holding hands under the table."
    man_say "And there you go. If you need anything else just let me know."
    audrey.say "Of course, thank you."
    "Audrey talks so causal if I were the waiter I never would have guessed what was going on."
    "It turns me on and makes me lust for her even more."
    "Audrey starts eating with one hand while she continues to stroke me and all I can do is keep watching her mouth work."
    audrey.say "You better start eating or that waiter is going to come over here wondering what is wrong with your food, and you are already looking a little red."
    "I realize she is right and look for the waiter, realizing he keeps glancing this way."
    "I quickly pick up my fork but only manage to take a couple bites."
    "This is impossible!"
    "I am hungry for something but it isn’t food."
    "This woman is driving me mad."
    "I finally just leaned into her neck like I am whispering sweet things into her ear, but really I am whimpering and begging her to stop."
    mike.say "Audrey, enough… I can’t take much more."
    "That just makes her take a stronger grip and start stroking harder."
    "I grunt and grab hold of her arm."
    show audrey eat handjob transparent orgasm
    mike.say "Audrey-I’m going to-."
    "Before I can say anything I cum as a tremor goes through my body."
    show audrey eat handjob transparent orgasm cumshot
    "I close my eyes tight and have to lean onto her shoulder to not fall out of my chair, still holding onto her wrist maybe a little to tight as I hear her laugh at me."
    hide audrey
    show audrey eat transparent pants dick
    "When I finally manage to calm back down and catch my breath Audrey is licking her fingers clean before she pushes her chair out and stands up."
    mike.say "Where are you going?"
    audrey.say "Home. I’m a bit tired."
    "With a smirk she walks away just as the check comes."
    "I look at the bill and then down at my pants and see the large stain on the front of them."
    "There is no way I am walking out of here without someone noticing."
    "And Audrey is already far gone so I don’t even have her to walk in front of me to hide it."
    "She wasn’t going to get away with this one once we got back to the apartment."
    $ renpy.end_replay()

label gal_audrey_event_06:
    call gallery_anonymous50000_setup_hero

    call gal_setup_audrey

    $ game.room = "personal"
    scene bg personal

    show audrey
    "I can see her mouth moving, and from way she's standing, I know she's still insulting me."
    "There's just nothing else apart from the unshakable feeling that I want her to stop."
    "I just know that want her to shut up - and I don't care how it happens."
    "I just want the words to stop coming out of her filthy, disgusting mouth..."
    "My hand moves before I realise what I'm doing, and far faster than I thought I was capable of moving."
    "Audrey's words are choked off raggedly and her eyes bulge with shock and what looks like genuine fear."
    "Simply relieved to have her stop speaking, I feel a similar sense of shock as I it dawns on me just why she shut the up."
    "As reality comes back to the fore, I see my own hand clamped firmly around Audrey's throat, squeezing hard."
    "For a moment, I genuinely can't make sense of what I'm doing, and so I keep on doing it."
    "In the end, it's Audrey's expression that makes me snap out of it."
    "I can see that beneath the real fear, there's a glimmer in her eyes that belies a deeper emotion."
    "This only starts to make sense when I notice that she's not struggling against me in any real sense."
    "In fact, my grip doesn't feel strong enough to choke the life out of her now that I can feel my limbs once more."
    "So the reddening of her cheeks and the sweat starting to bead at her temples must be on account of something else entirely."
    "I let go of her with some considerable effort, and she staggers to my desk."
    "Once there, Audrey takes a series of deep, rasping breaths as she eyes me in a disturbing manner."
    "Shouldn't she be mad, screaming for help or threatening me with, well...anything right about now?"
    "Instead, she almost looks like her eyes are eating me up."
    mike.say "Audrey...I'm sorry...I don't know what came over me..."
    "In response, her smile is, if anything, a bit unnerving."
    show audrey happy
    audrey.say "Heh...heh...I do, [mike.name]..."
    audrey.say "You just accidentally behaved like a real man for a change..."
    audrey.say "But don't worry...you're already turning back into a little pussy..."
    "She let's out a cough before she can go on."
    audrey.say "I can practically hear your cock withering up back inside of you right now."
    audrey.say "You should see if one of the guys in the office wants to fuck the puckered little hole it leaves behind and call you his bitch!"
    menu:
        "Give her what she deserve":
            "My free hand flashes out, catching Audrey a vicious slap with the palm of my hand."
            "A seconds later she feels the other side as it deals her a backhander on the return."
            "Before she can as much as cry out, I force her head down onto the desk and hold it there, hand in her hair."
            "I spread her legs by kicking at her heels until she does as I desire, and then I press my weight onto her as she's leant over the desk."
            "The hand not pinning her down yanks her skirt up to her waist and then roughly tugs down her pantyhose and knickers almost to her knees."
            "I seem to have lost the power of speech this entire time, as though no words will explain what I'm doing or why."
            "The first sound that I hear Audrey make is a strained moan as I rub my fingers harshly against her pussy."
            "For some reason, the fact that it's already moist, the scent of it detectable on the air, makes me even more incensed."
            "I push first two, then three and finally four fingers into Audrey's slippery lips."
            "This isn't some attempt to coax her gently towards being ready for it."
            "More like it's a way of mocking and humiliating while she's helpless."
            "Even as she makes more incoherent sounds, I feel my desire to degrade her growing alongside my cock."
            "I drag my fingers out of her and almost tear open my flies."
            hide audrey
            show audrey desk
            "Leaning in close, I make sure Audrey can feel the head of my cock against her burning pussy."
            mike.say "You remember this guy, Audrey?"
            "She moans again, making no sense whatsoever."
            mike.say "Sure you do - you were all over him the other night."
            mike.say "Until you ran off and left him in the lurch..."
            "I push myself just far enough inside of her to get the reaction I'm looking for."
            mike.say "He wants to show you what you missed out on by cutting and running..."
            mike.say "And this time, he's not taking no for an answer!"
            "I don't want to make this some kind of kinky tease for her, so I shove myself inside as roughly as I can."
            "She makes a sound that's more like an animal that's been kicked in the gut than a human being."
            "If I'm honest, I get more gratification from that sound than I do the sensation of being inside of her."
            "My incandescent rage means that I barely perceive what my cock is feeling."
            mike.say "You had me open and exposed back then, Audrey..."
            mike.say "What do you say about returning the favour, eh?"
            show audrey desk up
            "I pull her up by her hair just so that I can reach around and grasp the front of her blouse."
            "The fabric rips almost without effort, and I begin to tear it apart."
            "From there it's all too easy to spill Audrey's large breasts out and onto the desk."
            "That done, I push her head back down, pressing the exposed orbs against the wood."
            "I can't see it happening, but I get a perverse thrill at the thought of Audrey's nipples being rubbed abrasively across the desktop."
            "Audrey's hands are groping amongst the papers and paraphernalia on my desk now."
            "Her fingers clasp around and crease up handfuls of paper as I keep on pounding into her the whole time."
            "Suddenly I have a moment of clarity, realising that there are several heavy objects well within her reach."
            "She could snatch one up and swing it at me with ease, should the idea form in her mind."
            show audrey desk up drool
            "But then I catch a glimpse of Audrey's face in the reflective surface of the window."
            "And I instantly know that there's no way she could manage such a thing."
            "Audrey's cheeks and forehead are a vivid shade of red, her eyes crossed and almost rolling back into her head."
            "Her tongue is lolling out of her mouth as she pants like an exhausted dog."
            "I've never seen anything like it before...and it's strangeness snaps me back to reality."
            "What freaks me out isn't the extreme nature of her expression, but the fact that it seems to suggest she's in a state of sheer ecstasy."
            "Already I can feel my heart rate slowing and my cock beginning to shrink."
            "I know that I should take more care, but I just can't help pulling out and stepping quickly away from Audrey."
            "Without me to support her, she crumples to the floor and lays there in an untidy heap."
            "Her body is still quivering even then, and I can hear her moaning as she rides out the last of what must be an orgasm."
            "All I can do is stare at her, wondering just what the hell motivates this baffling woman."
            "Did she actually..."
            "Is there a chance that she..."
            "Fuck - am I really thinking that she might have goaded me into doing this because she wanted it?!?"
    $ renpy.end_replay()

label gal_audrey_spanking_1:
    call gallery_anonymous50000_setup_hero

    call gal_setup_audrey

    $ game.room = "personal"
    scene bg personal

    show aletta
    "Aletta nods, clearly pleased to have me indulge her."
    aletta.say "You recall how you have that file where all of the mail keeps disappearing?"
    "I nod eagerly at the mention of the troublesome case she mentions, my interest piqued."
    mike.say "Of course I do - every letter the client claimed to have sent seemed to vanish into a black hole!"
    aletta.say "Oh, it wasn't anything so dramatic as that."
    aletta.say "More like disappearing into the shredder down in the mailroom!"
    mike.say "WHAT?!?"
    "I stand up and slam my hands down on the desk, more for the sake of making a noise than anything else."
    "Aletta's grinning like a Cheshire Cat by now, simply loving the reaction that she's managed to get out of me."
    "If she could, I really think she'd be making a satisfied purring sound too."
    aletta.say "Let's just say that I happened to walk in on Audrey this morning."
    aletta.say "And that I caught her red-handed - shoving all of the correspondence for that file into the shredder."
    "Trying to control my temper, I pick up the receiver of the phone on my desk and dial the number for Audrey's extension."
    audrey.say "Hello?"
    mike.say "Audrey, would you mind stepping in here for a moment?"
    audrey.say "Okay...sure, I'll be right there."
    mike.say "Thank you so much..."
    "It only takes one glance from my quietly seething expression to Aletta's gloating smile for Audrey to realise she's in some rather deep shit."
    show aletta at left
    show audrey at right
    "Credit where it's due though, she still makes a valiant effort to appear none the wiser as to what's going on."
    audrey.say "Erm...you said that you wanted to see me?"
    show aletta happy
    "Aletta simply can't keep herself from letting out a sudden laugh at the other girl's feigned innocence."
    aletta.say "He know all about it - I told him what I saw you doing in the mailroom, you stupid little bitch!"
    "I cast a quick glance at Aletta, catching her eye."
    menu:
        "Let Aletta stay":
            $ aletta_stay = True
            "I really should tell Aletta to get the hell out of here while I deal with Audrey in the only way that seems to work."
            "But there's just something about the gloating look that she has on her face right now that turns me on as much as the thought of spanking Audrey."
            mike.say "Audrey, get your ass here, right now and bend over the edge of my desk."
            mike.say "You deserve to be punished for what you've done."
            mike.say "And Aletta here deserves a reward, so she can watch me discipline you."
            "While Audrey slinks over to the indicated spot, Aletta looks shocked."
            "But I can't tell if she's more taken aback by the revelation that I'm about to spank Audrey or that I've invited her to watch."
            "Whatever the case, while she remains silent, I see that she also makes no effort to leave."
            "I nod at this, and she quietly closes the door as I push back my chair and go to stand behind Audrey."
        "Tell Aletta to leave":
            $ aletta_stay = False
            "I can see from the look on Aletta's face that she almost desperately wants to stay and see me chew Audrey out."
            "But the problem with that is the punishment I had in mind is a bit more extreme and definitely more corporal in nature."
            "I can't honestly go ahead with it if I'm going to have Aletta looking over my shoulder, so she's got to go."
            mike.say "Aletta, would you excuse us for a moment?"
            mike.say "Audrey and I have to straighten a few things out in our working relationship."
            mike.say "And as I'm sure you know, disciplinary matters are strictly confidential."
            "I can tell from the irritation on Aletta's face that she's loathe to give in, but I've got her on a technicality."
            "She gives me a terse nod and strides out, leaving me alone with Audrey."
            hide aletta
            mike.say "Audrey, get your ass here, right now and bend over the edge of my desk."
            mike.say "You deserve to be punished for what you've done."
    "As much as I know that this is pretty much what Audrey's been trying to push me into doing for some time now, I'm simply too hot to back down."
    "Before she was just playing stupid pranks on me around the office, but this has been a cause of stress for me in the past few weeks."
    "If she thought that getting me mad was going to be some kind of game, then I'm determined to prove her wrong."
    hide aletta
    hide audrey
    show spank audrey
    "Without a word of warning, I clap a hand on Audrey's thigh."
    "The blow is hard enough to make a slapping sound, and I hear her gasp in surprise - maybe even arousal."
    "With my other hand on the back of her neck, I squeeze one of her buttocks as hard as I dare, making her gasp again."
    mike.say "I used to think that you were just being playful, Audrey."
    mike.say "I used to think that you were kind of the office clown around here."
    "I give her ass another hard squeeze, just to keep her attention focussed on what I'm saying."
    mike.say "But now I see that I was wrong, and Aletta's right."
    mike.say "Only you're not a stupid little bitch - you're a spiteful little bitch!"
    "This time I practically crush her buttock in my hand, sure that I must have left bruises on her behind."
    "Audrey squeals at the sensation, trying to keep from making enough noise to have someone look in on us to see what's the cause of it all."
    mike.say "What you did caused me a lot of hassle."
    mike.say "It was a real pain in the ass."
    mike.say "So now I'm going to give you a pain in the ass in return..."
    "I deliver the first slap with the palm of my hand almost before the words are out of my mouth, giving Audrey no time in which to prepare."
    "Even though I start out slowly, actually trying to make a true punishment out of this, I can't help quickening my pace."
    "For all of her yelps and cries of pain, I can tell just how much Audrey must be enjoying what I'm doing to her right now."
    "Soon all thought of actually inflicting pain on her for the sake of teaching her a much needed lesson falls by the wayside."
    "All I can think about is the sight of her curvaceous body bent and prone over my desk."
    "The sound of her panting breath is making me breathe heavily almost in sympathy."
    "And every time my hand makes contact with her ass, I can't help but marvel at just how good it feels."
    "By now my cock is so hard that I can feel it pressing against the waistband of my shorts."
    "The only thing covering Audrey's reddening buttocks and what lies between them is a flimsy pair of panties."
    "It would be so easy to pull them down and discipline her in another way entirely."
    "My hand hovers over my flies for a moment..."
    "But then I seem to snap back to reality, as the weight of what I was thinking of doing hits home."
    hide spank
    if aletta_stay:
        show audrey at right
        show aletta at left
        "Before I can do anything to dismiss Audrey from my presence, Aletta gives her a vicious shove in the small of the back."
        aletta.say "Now run along, bitch - unless you want to be punished some more?"
        "Audrey looks back over her shoulder, as if contemplating whether or not to stand up to Aletta."
        "But then she turns and makes hastily for the door, and I think that I can see the beginning of tears in her eyes as she does so."
        "I slump down in my chair, wondering if I made the right choice in being so hard on Audrey."
        "But there seems to be no doubt in Aletta's mind, as she regards me with an admiration that almost seems to verge on actual physical hunger."
        hide aletta
    else:
        show audrey
        "I give her a rough shove in the small of the back, pushing her towards the door in order to let her know that I'm done with her."
        "She staggers a little as she tries in vain to regain a little of the defiance and dignity that the spanking has cost her."
        "Stopping at the door to my office, Audrey looks back for a moment, as if expecting me to say something."
        "But I just sit back down behind my desk and make a dismissive gesture with my hand, unwilling to lose the upper hand I hope that this has gained me in our relationship."
        "Somehow, I doubt that this will be the last time that I find myself having to get hands on when it comes to dealing with Audrey in the workplace."
    $ renpy.end_replay()

label gal_audrey_spanking_2:
    call gallery_anonymous50000_setup_hero

    call gal_setup_audrey

    $ game.room = "personal"
    scene bg personal

    show audrey
    "Audrey, of course, knows all about the dilemma that I'm currently wrestling with, can read it in my expression."
    "She keeps the smile on her face as she walks slowly around the side of my desk, holding my eye the whole time."
    "As she gets closer, I instinctively push my chair back in order to keep some distance between us."
    "But that only means that I collide with the back wall of my office as she keeps coming on."
    "Seeing that I'm out from under the desk, Audrey leans in closer and actually lowers herself until she's over my lap."
    hide audrey
    show spank audrey
    "And then she lays herself across my thighs, looking back over her shoulder with that same feigned innocence as she does so."
    audrey.say "Well, it sounds like I've been a very bad girl."
    audrey.say "So you're going to have to punish me...aren't you?"
    "I take a deep breath, already unable to concentrate on anything other than the weight of her across my lap."
    "If I'd been able to, then I should have told her to stay on her own side of the desk or else get he hell of my lap well before now."
    "Resigned to the fact that there's no way out of this, I begin to raise my hand to strike the first blow..."
    "But then I pause, considering the fact that I've already spanked Audrey in the past."
    "Surely if I'm going to mete out the same punishment again, I need to step things up a notch?"
    show spank audrey worktop
    "Lifting Audrey's skirt to reveal her buttocks, I quickly follow this action by grabbing the waistband of her panties and yanking them down as well."
    "For the first time since she stepped into my office, I hear a squeal that tells me events have taken a turn which Audrey had not anticipated."
    "This only serves to make me all the more intent on following through with the notion, and I give her bare ass a swift slap for the sake of getting things started."
    "The first couple of slaps are relatively gentle, just a taster of what's to come."
    show spank audrey worktop marks
    "But all the same, the cheeks on Audrey's face are soon as red as those of her backside."
    "As I step up the intensity of the blows, I hear her begin to yelp over the sound of my hand making contact with her buttocks."
    "Audrey wriggles and squirms relentlessly as I continue to spank her, pushing herself against my groin."
    "The effect is enough to make me hope that I don't have to get up and leave the office in a hurry any time soon."
    "Because if that were the case, I'd be walking out bent double right now."
    "Soon we seem to be lost in a world of our own, each getting off on what we're doing or having done to us."
    "So much so that neither of us hears the door to my office being opened..."
    hide spank
    show shiori work
    shiori.say "Good morning Mr [hero.family_name]!"
    shiori.say "I wondered if you wanted some...BUTTOCKS!"
    "I look up in horror to see Shiori standing in the doorway, face aghast at what she's just walked in on."
    mike.say "Shiori...it's...it's not what it looks like!"
    show shiori work blush
    "Who in the hell am I trying to kid?"
    "What else could this be, other than exactly what it looks like?"
    "Shiori stands rooted to the spot for what feels like forever, and then backs out of my office without saying another word."
    hide shiori
    "Both Audrey and I are perfectly still now that we've been left alone once more."
    "I begin to wonder if Shiori's barging in on us like that has ruined the moment, and whether I should just stop."
    "But my hand, which had come to rest on Audrey's backside, slightly between her buttocks, suddenly makes an intriguing discovery."
    show spank audrey worktop marks wet
    "Rather than being put off by what just happened, my fingertips can now feel just how slick and wet she's become as a result."
    "The dirty little bitch actually got turned on by us being caught in the act!"
    menu:
        "Finger Audrey's pussy" if False == True:
            "Up until this moment, I've been totally focussed on spanking Audrey's ass, to the point of ignoring everything else."
            "But now I find my finger unconsciously circling the edges of her pussy, feeling just how invitingly wet it's become."
            "Without saying a word or giving any other kind of warning, I begin to gently stroke the inner folds."
            "Audrey responds to this unexpected turn of events by gasping and then proceeding to twitch and wriggle."
            "Having her doing so in my lap is quite something, and so I just can't help but push my finger slowly inside."
            "Audrey's moaning by now, a sound that's somewhere between arousal and humiliation."
            "As if the combination of being seen with her panties down and now being fingered roughly is just too much, she begins to buck in my lap."
            "When her climax finally comes over her, Audrey pants and cries with the spasms of her pussy, exposed and with nowhere to hide for the sake of her dignity."
        "Fingers Audrey's ass":
            "My guess is that Audrey's expecting me to either keep on spanking her buttocks or else take advantage of her exposed pussy."
            "But this is supposed to be a punishment, and so what would be the point in giving her what she wants?"
            show spank audrey worktop marks wet ass
            "Instead I part her buttocks and push a finger firmly into her anus, enjoying the way in which it twitches and tries to resist me."
            "Mirroring the reaction of her sphincter muscles, Audrey lets out a cry of alarm and struggles to see what I'm doing to her."
            "But she's in no position to put up any kind of resistance, and I easily hold her down while pushing the finger in still further."
            "Slowly, Audrey's yelps of pain turn into subdued moans of acceptance and submission, as she feels me press in as deep as I can go."
            "Intrigued to see how pliable her ass is, I push in another finger and then a third, each with the reception of a rise in her moans."
            "Soon I feel like I'm engaged in the act of slowly turning Audrey into some kind of perverted glove-puppet."
            "Then, before I can even think of putting another finger inside of her, she begins to twitch and jerk."
            "I don't know exactly what brings her off this time, but she cums with most of my fingers buried deep inside of her ass."
        "Continues spanking Audrey":
            "Perhaps she thinks that I've stopped because the feel of her wet pussy is enough to distract me from the task that I've already started."
            "But one massive crack on her already red and ruddy buttocks from the flat of my hand is enough to dispel any such illusions."
            "If anything, Audrey resumes squealing and yelping even more loudly than before now that the spanking has begun anew."
            "In fact, she's becoming so loud by now that I'm starting to get seriously worried about someone hearing her and coming to investigate."
            "The only choice that I seem to have is between stopping entirely or pressing on with even more gusto."
            "And so I choose the latter option, now whaling on Audrey's ass for all that I'm worth."
            "I swear that I can almost see the ripples that spread out from each impact of my palm in slow-motion."
            "The sight reminds me of those films run at ultra-slow speeds to capture the sight of droplets hitting water."
            "But it's the desperate gasping that Audrey's beginning to make that eventually pulls me back into the moment."
            "Red-faced and panting almost desperately, I'm not sure that she can take much more of this."
            "I give her one final slap of epic proportions, and then leave her, gasping and sweating across my lap."
    $ renpy.end_replay()

label gal_bree_tv:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "livingroom"
    scene livingroom_night
    show bree
    mike.say "Let's watch some tv together."
    bree.say "Sure, why not."
    show tv bree
    "We watch some porn together."
    menu:
        "SM porn":
            pass
        "Femdom porn":
            pass
        "Gonzo porn":
            pass
        "Lesbian porn":
            pass
    "Bree seems to be quite excited by the sight."
    show couch fun bree
    "Bree wraps her fingers around my shaft and rolls her tongue out, licking up along my length."
    mike.say "O... oh wow..."
    mike.say "It feel so good."
    bree.say "I kind of knew this would please you."
    "Again, she licks up my shaft, up over the glans and over the tip."
    "What did I do to deserve the greatest roomate in the world?"
    "I wonder this as the excitement of her actions tingles up through my body."
    show couch fun bree cumshot
    "I can’t hold back and, with a groan, I release, shooting up onto her."
    "Cum sprays up onto her face, getting her nice and covered by my jizz."
    hide couch
    show couch fun bree facial
    "Bree smiles up at me, batting her half-lidded eyes up in my direction."
    bree.say "Enjoy this view, [mike.name],"
    "Bree takes a finger and slips a drop of my cum off of her face."
    "She then wraps her lips around my cock, moaning in delight at the taste."
    $ renpy.end_replay()

label gal_bree_fuck_date:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bedroom1"

    if not bree.get_flag_value("sex") > 1:
        scene bg street
        show bree
        "Holding hands for the first time, Bree and I decide to walk home."
        "The chat and laughter from the evening continues on the way back to the house."
        "Bree gets a little loud on occasion, but none of the stares that we get are enough to spoil our mood."
        scene bg livingroom
        show bree
        "Neither of us has a clue if Sasha's even in when we stagger through the front door."
        "But the thought that she might seems to have us both instantly in stitches for some reason."
        "I manage to mess up a knock knock joke as we stand in the hall, and I can't tell if Bree's genuinely amused or just laughing from sympathy."
        scene bg bedroom1
        show bree
        "Either way, it lasts until we're in my bedroom and the door closes behind us."
        "Bree almost collapses onto my bed, and I flop down beside her."
        if not bree.is_sex_slave:
            bree.say "I...I had a really nice time tonight, [mike.name]."
        else:
            bree.say "I...I had a really nice time tonight, Master."
        mike.say "Me too, Bree..."
        bree.say "Why are you always so nice to me?"
        if not bree.is_sex_slave:
            mike.say "Because you're my girlfriend...you are my girlfriend, aren't you?"
        else:
            mike.say "Because you're my slave...you are my slave, aren't you?"
        "Bree giggles, looking away for a moment."
        "I catch the barest hint of red on her cheeks as she takes a deep breath."
        "I sense that she's plucking up the courage for something."
        "Bree takes a deep breath, looking me in the eye as she takes my hand in her own."
        if not bree.is_sex_slave:
            bree.say "Yeah, [mike.name]...I'm your girlfriend."
            bree.say "And I want to do the kind of things that a boyfriend and girlfriend to together..."
        else:
            bree.say "Yeah, Master...I'm your slave."
            bree.say "And I want to use me in everyway a Master can use his prized sex slave..."
        play music "music/Neighborhood_Toys/inside_deep_note.mp3" loop
        "I can feel my heart begin to pound in my chest in anticipation of just what Bree might have in mind."
        "And my body is already reacting without asking permission, as a bulge begins to show in the front of my pants."
        "Bree follows my eyes downward, seeing the same evidence of my arousal."
        "She giggles at the sight of it, her cheeks colouring in a way that somehow makes her look even cuter."
        "Bree slides off of the bed and kneels before me, encouraging me to strip off my shirt."
        "While it's only half over my head, I can already feel her hands unbuttoning my pants and then unzipping my flies."
        "Tossing away my shirt, I'm treated to the sight of Bree enthusiastically pulling down and then off both my pants and my underwear."
        show bree naked
        "I could return the favour and help Bree strip off her own clothes."
        "But I'm just too taken with the sight of her revealing herself a little at a time to be able to do anything but watch in silence."
        "I have no idea of what Bree intends to do next, and once she's totally naked, I can't think of anything else at all."
        "So I simply stare at her, waiting with baited breath to see what happens next."
    else:
        play music "music/Neighborhood_Toys/inside_deep_note.mp3" loop
        scene bg bedroom1
        show bree
        "It's not like this is the first time Bree's ever set foot inside of my bedroom."
        "But there's still an odd feeling in the air, as if neither of us really knows what to do next."
        "We glance at each other and then quickly away again."
        "And then Bree seems to find the courage from somewhere to break the awkward silence between us."
        bree.say "This is so stupid!"
        mike.say "Yeah, I know..."
        bree.say "We're sitting here, acting like a couple of strangers!"
        "I shrug at her comment."
        mike.say "Well, this is kind of a new situation for us to be in together..."
        mike.say "I guess I'm just afraid that I'm going to say something stupid or mess up!"
        "Bree's laughter at this makes me think I've done just that."
        bree.say "I was thinking the exact same thing!"
        bree.say "Is it the thought of us being in your room?"
        bree.say "We can go across the hallway to mine, it you'd like?"
        mike.say "I'm not sure it's the location that's the problem..."
        "It's about this time that both of us seem to stop talking at the exact same moment."
        "Words might have failed us, but I swear I can feel us begin to communicate on another level entirely."
        "Looking each other straight in the eye, I feel Bree's hand reach out for mine."
        "Our fingers twine together, and we finally close the distance between us."
        hide bree
        show expression "bree kiss "+bree.get_clothes()
        "She's as tentative as me when we begin to kiss, and so it's a slow, sensual process of almost feeling each other out."
        "But with each pass we make, I can feel her instinctively pulling closer to me, until we're pressed together, belly-to-belly."
        "Rather than making the whole thing chaste, I find that Bree's need to build her confidence with me means my own passion builds at the same time."
        "This means that by the time we're wrapped up in a close embrace, my anticipation is becoming almost unbearable."
        "I can her Bree making little sighing and almost mewing sounds between kisses, almost like a preamble for what's still to come."
        "Her hand begins to explore my body, travelling over my stomach and down, below my belt."
        "Here, Bree finds the unavoidable proof of just what kind of an effect she's having on me."
        "She breaks the kiss for a moment, stroking my cock through the fabric of my pants."
        "And then she shoulders off her jacket and begins to pull off her top."
        "As if suddenly brought back to life by Bree's example, I start to strip off my own clothes a second later."
        hide expression "bree kiss "+bree.get_clothes()
        show bree naked blush
        "Bree and I have seen each other every day for as long as we've been living under the same roof."
        "But this is the very first time that we've seen each other naked."
        "I couldn't have imagined anything that would come close to doing the sight of her unclothed body justice."
        "She's just perfect - smooth skin, flawless curves, pert breasts and blonde hair tumbling over her shoulders."
        "And then there's the bashful expression on her face and the blush spreading across her cheeks."
        "Is she blushing from embarrassment?"
        "No, I realise in that moment that I'm staring at her like a starving man seeing food."
        "I look away quickly."
        mike.say "I...I didn't think you could look any more beautiful, Bree..."
        mike.say "But I was wrong!"
        "There's a look in her eyes that takes a moment for me to understand."
        "It's like a glistening, almost as though she's going to shed a tear."
        "But then I finally understand that I've managed to say just the right thing at just the right moment."

    $ bree.set_flag("tittyfuck")
    menu:
        "Has Bree given you a boobjob before?"
        "Yes":
            bree.say "Um, well like, do you want me to do it again?."
            bree.say "Show my appreciation..."
            mike.say "Yes."
            "Bree slides off of the bed and kneels before me."
            "I have no idea of what Bree intends to do next, and once she's totally naked, I can't think of anything else at all."
            "So I simply stare at her, waiting with baited breath to see what happens next."
            show bree boobjob
            "Bree takes me by surprised when she leans forward and presses my cock between her breasts."
            "I would have been blown away (if you pardon the pun) by either a blow-job or just her hands."
            "They're soft and yet firm at the same time, and so warm I can't help biting my lip at the sensation."
            bree.say "H...How does it feel?"
            "Bree looks up at me as she whispers the question."
            "The faint blush across her cheeks has now become a flush that's turned both her cheeks red."
            mike.say "It feels...amazing!"
            "I try to say something romantic and manly, but the words just blurt out of me all the same."
            "She smiles, and I feel that my own nervousness has somehow helped to stamp down her's too."
            "Bree begins to move her breasts up and down, slowly and steadily."
            "Pinned between them, I feel my cock pulled and pressed in sympathy."
            "I've had this kind of treatment before, but not from a girl that I liked as much as Bree."
            "Which is already making the whole thing feel so much better than the last time I can recall."
            "By now, she's settled into a steady rhythm that it's hard to describe in as anything other than divine."
            "But I can feel her beginning to speed things up a little more as time passes."
            "All the while, she keeps catching my eye, seeking for my approval of what she's doing."
            show bree boobjob wink
            bree.say "Do...do my tits feel good around your c...cock?"
            "I've never heard this kind of talk coming from Bree's mouth before this moment."
            "She's trying her best to talk dirty, stumbling over the words in embarrassment."
            bree.say "Uh...oh, it looks so good to me..."
            "Somehow the fact that she's no good at this makes it all the more endearing to hear."
            bree.say "I...I can't wait for it to go pop in my face..."
            "I've started moving my cock up and down in the tight cleft of her breasts now."
            "Sweat from both our bodies making it move that much faster with little effort."
            mike.say "Fuck, Bree - you're so damn hot..."
            "I'm muttering the words, but I guess that she hears them, as I can feel her efforts redouble."
            "Bree's nipples are getting pressed into my stomach with the force that we're rubbing against each other now."
            bree.say "[mike.name]...will you cum soon?"
            "Bree's voice is quiet and yet filled with intensity as she asks the question."
            mike.say "Yeah...I think I'm on the brink."
            bree.say "I want to make you...make you cum."
            if bree.is_sex_slave:
                bree.say "Please use me, Master."
            bree.say "Come on me...cum for me..."
            bree.say "Please?!?"
            "The look on her face as she literally pleads for me to cum over her is all I need to lose it."
            show bree boobjob cumshot
            mike.say "Oh, god - Bree!"
            hide bree
            show bree boobjob facial body
            "Bree makes little strangled cries as she's spattered across the face with my cum."
            "It's hard to tell if they're from surprise, disgust or satisfaction."
            show bree boobjob facial lick finger
            "Before she finally releases my cock from between her breasts, Bree licks the last droplets of cum from the tip of her fingers."
            "I can't keep from almost grabbing her in a bear-hug the moment that she relaxes."
            "I pull Bree under the covers with me, feeling a second burst of energy run through me."
        "No":
            show bree boobjob
            "Bree takes me by surprised when she leans forward and presses my cock between her breasts."
            "I would have been blown away (if you pardon the pun) by either a blow-job or just her hands."
            "They're soft and yet firm at the same time, and so warm I can't help biting my lip at the sensation."
            bree.say "H...How does it feel?"
            "Bree looks up at me as she whispers the question."
            "The faint blush across her cheeks has now become a flush that's turned both her cheeks red."
            mike.say "It feels...amazing!"
            "I try to say something romantic and manly, but the words just blurt out of me all the same."
            "She smiles, and I feel that my own nervousness has somehow helped to stamp down hers too."
            "Bree begins to move her breasts up and down, slowly and steadily."
            "Pinned between them, I feel my cock pulled and pressed in sympathy."
            "I've had this kind of treatment before, but not from a girl that I liked as much as Bree."
            "Which is already making the whole thing feel so much better than the last time I can recall."
            "By now, she's settled into a steady rhythm that it's hard to describe in as anything other than divine."
            "But I can feel her beginning to speed things up a little more as time passes."
            "All the while, she keeps catching my eye, seeking for my approval of what she's doing."
            show bree boobjob wink
            if not bree.is_sex_slave:
                bree.say "Do...do my tits feel good around your c...cock?"
            else:
                bree.say "Do...do my tits feel good around your c...cock, Master?"
            "I've never heard this kind of talk coming from Bree's mouth before this moment."
            "She's trying her best to talk dirty, stumbling over the words in embarrassment."
            bree.say "Uh...oh, it looks so good to me..."
            "Somehow the fact that she's no good at this makes it all the more endearing to hear."
            bree.say "I...I can't wait for it to go pop in my face..."
            "I've started moving my cock up and down in the tight cleft of her breasts now."
            "Sweat from both our bodies making it move that much faster with little effort."
            mike.say "Fuck, Bree - you're so damn hot..."
            "I'm muttering the words, but I guess that she hears them, as I can feel her efforts redouble."
            "Bree's nipples are getting pressed into my stomach with the force that we're rubbing against each other now."
            bree.say "Do...do my tits feel good around your c...cock?"
            if not bree.is_sex_slave:
                bree.say "[mike.name]...will you cum soon?"
            else:
                bree.say "Master...will you cum soon?"
            "Bree's voice is quiet and yet filled with intensity as she asks the question."
            mike.say "Yeah...I think I'm on the brink."
            bree.say "I want to make you...make you cum."
            if not bree.is_sex_slave:
                bree.say "I want you to use me, [mike.name] - use me to get off."
            else:
                bree.say "I want you to use me, Master - use me to get off."
            bree.say "Come on me...cum for me..."
            bree.say "Please?!?"
            "The look on her face as she literally pleads for me to cum over her is all I need to lose it."
            show bree boobjob cumshot
            mike.say "Oh, god - Bree!"
            hide bree
            show bree boobjob facial body
            "Bree makes little strangled cries as she's spattered across the face with my cum."
            "It's hard to tell if they're from surprise, disgust or satisfaction."
            show bree boobjob facial lick finger
            "Before she finally releases my cock from between her breasts, Bree licks the last droplets of cum from the tip of her fingers."
            "I can't keep from almost grabbing her in a bear-hug the moment that she relaxes."
            "I pull Bree under the covers with me, feeling a second burst of energy run through me."
    menu:
        "Anal":
            "I can hear panting in my ears right now, but I can't be sure if it's coming from Bree, myself or the both of us."
            "Not that it matters, as I turn Bree around to face away from me and guide her down onto the bed, not giving her time to question or object."
            "As she clambers onto the mattress, she's forced to go down on all fours to avoid falling onto her face."
            show bree doggy anal
            "And before she can either sit back up or try to lie down on her belly, I take a firm hold of her around the waist."
            "Bree seems to understand the gesture, and remains obligingly down on all fours as I climb up behind her."
            "She can't know what I'm intending to do to her, and the fleeting glances that she gives me over her shoulder are testament to this."
            "But I'm enjoying her being in the dark, and so am in no mood to offer her any solid clues as to my intentions just yet."
            "Instead I make a point of seizing her buttocks, one in the palm of each hand, and massaging them as though I was kneading dough."
            "Bree moans at the sensation, the movement creating sympathetic twinges from between her thighs."
            "Slowly, I part her buttocks to reveal the crease that they serve to hide from me."
            "And there, glistening like a wondrous prize, is the sight of Bree's tight little pussy."
            "It's already so wet that I can smell it's scent, almost quivering with anticipation enough for the eye to perceive it."
            "But my goal is just a little way above it, a much more challenging and rare objective."
            "It'd be so easy to just slip inside of Bree's pussy right now..."
            "And so maybe that's why I choose the more demanding option."
            "And maybe that's why she's so surprised when I do so."
            "I rub my fingers along the sides of Bree's pussy, collecting a little of the juices flowing so freely there."
            "As she squeals in genuine surprise, I use this to lube up the head of my cock."
            show bree doggy anal speed
            "A moment later, I spread her buttocks wider still, and then begin to push my way into her ass."
            "Where she squealed before, Bree now lets out a long, low moan as she feels my cock forcing its way inside of her."
            "In contrast to the welcome that her pussy had laid out for me, her ass is as tight as can be."
            "It feels incredible as the muscles squeeze against me, trying in vain to keep my cock from penetrating further."
            "There's nothing but forward motion of short pauses to begin with, as I battle against Bree's body."
            "She's doing nothing to stop me on a conscious level, but the need to fight for every inch is making me all the more determined."
            show bree doggy anal speed ahegao
            "By the time I'm almost balls deep into her, Bree's clawing at the sheets and tossing her head around like an animal on heat."
            "And then, it's as if her body finally surrenders to the inevitable, and the walls come down all at once."
            "I feel the last shred of resistance drain away, and her muscles accept the inevitable."
            "Like a doe that needed to be conquered by a rutting stag, Bree's body melts beneath me."
            "And only then do I really start to fuck her ass."
            "Now the thrusts that I begin to push into her with are hitting on already spent, exhausted muscles."
            "This means that Bree feels the full force of my every movement with nothing at all held back."
            "Every second that I'm inside of her makes her legs, stomach and arms shudder with sensation."
            "I can see her breasts shaking in sympathy, her head hanging down in sheer submission."
            "It's as though, by bending her ass to my will, I've unlocked the key to conquering every part of her body afterwards."
            "Right now I can't imagine this hole being meant for anything but taking my cock."
            "And the resigned nodding that Bree's head has settled into seems to confirm me as being the one in charge."
            show bree doggy -noone anal cuminass
            "By the time that I make one final push into her, spending myself in the effort, I doubt Bree could have objected if she'd tried."
        "Doggy":
            menu:
                "Use a condom":
                    $ CONDOM = True
                "Do it raw":
                    $ CONDOM = False
            "Bree offers no resistance whatsoever as I turn her around and push her gently onto the bed before me."
            "For a moment she goes to lay flat upon her stomach, but I put a hand at the top of each of her thighs and pull her upright once more."
            "She seems to get the message, and raises herself up on her elbows and knees, shuffling the last bit of the way onto the bed."
            "I climb up behind her, noting the look of anticipation on her face as she glances back, over her shoulder."
            "I can see Bree's breasts, still swaying slightly from the momentum of her movements."
            "I can see her buttocks, standing still and unprotected before me."
            "As I part them to reveal her already glistening pussy, I hear a faint moan of anticipation from her other lips."
            "And that makes me want her all the more."
            menu:
                "Accidental anal?"
                "Yes":
                    show bree doggy anal
                    "Bree moans more audibly as she feels my cock begin to push its way into her."
                    "It's a sensation that I can certainly appreciate, as she's much tighter than I'd anticipated."
                    "I try not to be dissuaded by this unexpected discovery, instead redoubling my efforts."
                    "Bree actually cries out in response to this, yelping and sighing more with every inch that I make it into her."
                    "It's baffling me how I could have just seen her so wet and ready for this, yet find so much resistance."
                    "Glancing down to see if I was mistaken, I soon discover the actual source of the problem."
                    "I'm not in Bree's pussy after all, but by now, balls deep in her ass!"
                    mike.say "Whoops!"
                    "Bree looks back at me over her shoulder, her expression not outraged or angry in any way."
                    "In fact, she looks pretty accepting of what I've been doing to her..."
                    menu:
                        "Pull out, Pull out!":
                            show bree doggy fuck dickout
                            "I pull out of Bree's ass as quickly as I can manage, still trying to be as gentle as I can with her."
                            "But the sigh of (what I assume is) relief that she lets out while I withdraw makes me wonder if I've misjudged the situation entirely."
                            mike.say "Erm...Bree...I'm sorry."
                            mike.say "That was kind of an accident..."
                            if not bree.is_sex_slave:
                                bree.say "Ah...It's okay, [mike.name]...really it is."
                                bree.say "Just warn me the next time you want to go there, okay?"
                            else:
                                bree.say "Ah...It's okay, Master...really it is."
                            "I nod quickly."
                            mike.say "Do you still want to..."
                            bree.say "If you do too..."
                            "With that, she looks away a little, as if inviting me to try again."
                        "Keep going":
                            show bree doggy anal speed
                            "I choose to take the fact that Bree's not telling me to stop as tacit approval for what I'm doing."
                            "Rather than stopping, I begin to thrust into her that much harder and with more force than before."
                            "As she's still looking back at me over her shoulder, I can see the instant effect this has upon Bree's expression."
                            "Her eyes seem to lose their focus and her features almost slacken a little in response to the way she's being used."
                            "A part of me feels as though, in her acceptance, she's become almost like a passive receptacle for my desires."
                            "This impression is only helped by the fact that she makes no sounds that could be taken as words from this point on."
                            "Instead, Bree begining to gasp and almost yelp like a dog."
                            "I feel as though with every push into her from my cock, she becomes ever more like a beast that's being mounted."
                            show bree doggy anal speed ahegao
                            "Any issues that I might have had from there being no natural lubrication from Bree's ass is no longer a problem."
                            "Thanks to the sheer amount that we're sweating, she's as wet and slippery down there as her pussy could ever be."
                            "I can see her hands grabbing at the bedclothes, gripping onto them as if for dear life."
                            "The only sounds that she's making now are coming in the form of low groans, almost turning into growls."
                            "I've never seen Bree like this before, as though being fucked up the ass is turning her into a primitive, yowling animal."
                            "Part of me is worried that I've gone too far, but the larger part of me is simply too aroused to even think of stopping."
                            "And now it's my turn to let out an animalistic cry, as I feel myself cuming."
                            if not CONDOM:
                                menu:
                                    "Pull out":
                                        "I managed to pull my cock out of Bree's ass the second before I cum."
                                        "Suddenly left a gaping void, I see her shudder as her backside finally relaxes."
                                        show bree doggy fuck dickout cumshot
                                        "Her buttocks quiver as I splatter them with a shower of white."
                                        hide bree
                                        show bree doggy fuck dickout cumonass
                                        "Bree seems to shiver bodily more with each drop that lands upon her naked, exposed skin."
                                    "Cum inside":
                                        "I didn't think that I could possibly push any further inside of Bree than I already had."
                                        "But as I cum, I thrust with such determination that she almost screams from the sensation."
                                        "A moment later, her arms and legs collapse beneath her, and Bree's head slumps onto the pillows."
                                        show bree doggy anal cuminass
                                        "Even once it's over, Bree doesn't snap out of her stupor."
                                        "Instead, she only manages to turn her head a little, so that she can stare at me out of the corner of her eye."
                                        "Her expression is still that of a stunned animal, not fully conscious of what just happened or why."
                            else:
                                "I can't stop now, and I'm pretty sure that Bree wouldn't want me to either."
                                "I push further into her than I ever thought possible, making her squeal like an animal caught in a trap."
                                "Bree's limbs begin to shake, and then they go limp as she collapses onto the bed."
                                show bree doggy -noone anal cuminass
                                "Even after I've climaxed whilst do deep inside of her ass, Bree doesn't stir from where she fell."
                                "All I can do is pull myself gingerly out of her and take care of the condom still clinging to my cock."
                            hide bree
                            "To me, it feels like what we just did was amazing, and I fall back onto the bed in a state of satisfied triumph."
                            show bree naked blush
                            "But the moment that Bree regains her senses, she darts off of the bed."
                            "She hurriedly gathers up her clothes, not even bothering to dress, her face bright red as she does so."
                            "Then she almost runs out of the room, and I hear her cross the hallway, slamming her own bedroom door behind her."
                            "I begin to wonder if I really messed up back there."
                            "Or maybe Bree's just embarrassed at being taken up the ass without warning?"
                            "Either way, it's not how I'd have wanted things to work out."
                "No":
                    pass
            show bree doggy fuck pussy
            "I don't make straight for Bree's pussy with my cock, instead allowing it to rub against the folds and lips for a little while."
            "My reward is to feel her shudder in anticipation and let out a series of little moans as she's teased with the promise of what's still to come."
            "By this time, Bree is literally wet and almost leaking onto me."
            "And so when I finally adjust my hips just so, I slide into her as smoothly as if she was greased slick."
            "I go slowly, knowing just how much she's wanting this, and hoping to make her savour the feeling as much as possible."
            "Bree tosses her head more with every inch that I push into her, almost reacting to my movements before I can make them."
            "Indeed, she begins to try to push herself backwards, wanting to have more than I'll allow her."
            "But I take a firm hold of her buttocks, using my arms to arrest her progress."
            "Bree struggles and whines at this, like a dog denied a treat by its master."
            "And so I'm forced to reward her by pushing the last few inches into her, until I can go no deeper."
            "She writhes as I do this, lowering herself to the mattress so that my angle of entry is as acute as possible."
            "At the same time, Bree grabs handfuls of the bedclothes, almost tearing at them in her passion."
            "I'm going as fast as I can by this point, the sound of my thighs slapping against her buttocks a sharp crack."
            "Bree buries her face in the pillows, but I can still hear her moans and cries, muffled as they are."
            "I can't keep this up much longer - something's got to give!"
            if not CONDOM:
                menu:
                    "It's not worth the risk":
                        show bree doggy fuck dickout
                        "I manage to keep my head and pull out just before it's too late."
                        "I hear Bree sigh in unconscious disappointment, but I know she'd have been rather more irate to feel me cuming inside of her."
                        "The consequence of my conscientiousness is that she almost instantly gets showered with all that I have to give."
                        "It spatters down on the small of her back, running down her spine and between her buttocks."
                        "She looks at me with an embarassed expression on her face."
                        show bree naked blush
                        bree.say "Wow...that was crazy!"
                        bree.say "I honestly thought you were going to cum in me for a moment back there!"
                        "I shake my head, still breathing a little heavily from my exertions."
                        mike.say "I know...it was touch and go for a while!"
                        mike.say "You get me so worked up with passion, Bree - I think we need to use a condom in future!"
                        "My compliment does nothing to keep her from blushing all the more."
                        "Bree doesn't say anything more, but she wraps her arms around me in an embrace that's worth a thousand words."
                    "Cum inside":
                        "I'm too far gone to even think about pulling out of Bree by now, and so I press on regardless."
                        if not bree.get_flag_value("pill"):
                            "She must realise what's going on, as I feel her begin to wriggle almost desperately."
                            "But she's given up too much of her leverage in lowering herself down to allow me further in, and she can't hope to free herself in time."
                        "As I cum into her, I press down with all of my weight, making sure that she stays put until I'm utterly spent."
                        show bree doggy fuck pussy cuminpussy
                        "I can hear Bree whimpering and moaning at the feelings of ecstasy she's experiencing and the knowledge of what I've done to her."
                        "But I'm too exhausted to either feel triumphant or else let the implications of it all sink in."
                        "So I lie down on the bed and leave Bree to deal with it on her own for a while."
                        show bree naked blush
                        if bree.love >= 150 or bree.get_flag_value("pill"):
                            "Bree looks around at me eagerly, even as my cum is starting to drip out and run down the inside of her thighs."
                            if bree.is_collared:
                                bree.say "Mmm...I feel so good when you fill me up to the brim Master!"
                            else:
                                bree.say "Mmm...I feel so good when you fill me up to the brim!"
                            bree.say "All warm and melty inside, like you've turned my pussy into a jar of warm honey..."
                            "I can't help laying myself atop her as she says this, covering her body with mine."
                            mike.say "I promise that next time, I'll lick that pot clean!"
                            "Bree laughs as we collapse onto the bed together in a tangle of sweaty limbs."
                        else:
                            bree.say "[mike.name]...you're gonna..."
                            "But it's way too late for that now, and I feel myself letting go inside of her."
                            "I expected Bree to freak out and instantly try to clamber out from under me, at least chew me out verbally."
                            "So when she stays perfectly still and allows me to thrust my last into her, I'm more than a little puzzled."
                            "Afterwards, she gasps as I pull out, a strange look of fear and...what looks like excitement, in her eyes."
                            mike.say "Bree, I'm sorry - I..."
                            "She holds a hand up and shakes her head, silencing me."
                            bree.say "Don't say it..."
                            bree.say "Just please, use a condom next time...okay?"
                            "I nod hastily, already seizing upon the mention of the next time as a possible sign."
                            "Hopefully I've not marked my card with her permanently here."
            else:
                "This is it, I let go of myself and cum without restraint."
                show bree doggy -noone fuck pussy condom
                "Bree bucks beneath me, my own orgasm seeming to push her over the brink herself."
                "Even though I'm absolutely spent, I use the last of my energy to make sure she feels all of it that I can manage."
                "In the end, I don't so much pull out of Bree as slide out as I collapse onto the bed."
                show bree naked blush
                "A moment later, I feel her snuggling against me, pushing her way into my arms."
                if not bree.is_sex_slave:
                    bree.say "Oh, thank you, [mike.name] - that was perfect!"
                else:
                    bree.say "Oh, thank you, Master - that was perfect!"
                "I don't think she's ever looked as beautiful to me as she does right now."
                "She fits into the crook of my body so well that I don't even need to move an inch."
        "Missionary":
            menu:
                "Use a condom":
                    $ CONDOM = True
                "Do it raw":
                    $ CONDOM = False
            "I take Bree firmly by the hand and lead her over to the side of the bed."
            "She still seems nervous, stealing glances at me as we go and smiling weakly."
            mike.say "You don't have to be afraid, Bree."
            if not bree.is_sex_slave:
                mike.say "I want you so badly right now - but whatever happens, you can always say no."
                "Bree gulps audibly, but nods all the same."
                bree.say "O...okay, [mike.name]...I trust you."
                "I can see that she's aware of just how hungrily I'm looking at her right now."
                bree.say "You can...you can do whatever...whatever you want to do to me..."
            else:
                "Bree gulps audibly, but nods all the same."
                bree.say "O...okay, Master...I trust you."
                "I can see that she's aware of just how hungrily I'm looking at her right now."
                bree.say "You can...you can do whatever...whatever you want to do to me Master..."
            "I can see that she's aware of just how hungrily I'm looking at her right now."
            bree.say "You can...you can do whatever...whatever you want to do to me..."
            "I don't offer an answer to this, and simply begin to strip off her clothes."
            "Bree shudders a little, but makes no objection as I remove one item at a time."
            "Soon she's standing before me, totally naked."
            "I take far less time to strip off my own clothes, and then guide her down onto the bed."
            "Slowly, I climb atop her, making sure that my weight is lowered onto her gently and a little at a time."
            "Bree remains still and compliant, the only sound she makes being the sound of her quickening breath."
            "I part her thighs and begin to rub my now stiff cock against the folds of her perfect pink pussy."
            if bree.is_sex_slave:
                bree.say "Master..."
            "She's already slick and warm, so soft and inviting that I have to struggle to keep from taking her right there and then."
            "But instead, I continue to tease her with the promise of my cock."
            show bree miss dickout arm
            "All the while that I'm tormenting Bree's pussy, I make sure to rub my chest against her stiffening nipples."
            "At the same time, I keep on nuzzling and nipping at her neck, my hands entwined in her hair."
            "She tries to writhe and move beneath me, lowering herself in the hope of capturing my cock."
            "But I can feel her every effort coming and move just enough to keep her constantly frustrated."
            if not bree.is_sex_slave:
                bree.say "Please...[mike.name]...I want..."
            else:
                bree.say "Please...Master...I want..."
            "I lean in close, my lips next to her ear as she pushes her head back into the pillows, looking for release."
            mike.say "What do you want, Bree?"
            mike.say "Tell me, and you can have it...right now."
            "Bree let's out a strangled cry of frustration before she's able to reply."
            bree.say "Uhhh...your cock..."
            bree.say "I want your cock inside of me..."
            if not bree.is_sex_slave:
                bree.say "[mike.name], please...let me have your cock!"
            else:
                bree.say "Master, please...let me have your cock!"
            hide bree
            show bree miss fuck arm orgasm
            "Not wanting to disappoint her, I instantly oblige."
            "By now, I'm laid completely atop Bree, my arms pinning her shoulders and legs upon her thighs."
            "All it takes is a subtle movement and I'm inside of her in less than a second."
            "I don't go slowly, either - using my superior weight and angle to push as far into Bree as I can physically manage."
            "Not stopping until I feel my balls against her ass, I use my entire body to push her further downwards."
            "If she was struggling to get her words out before now, Bree loses the power of speech entirely at this point."
            "As I begin to thrust up and down, always careful never to fully pull out of her, she's reduced to mere cries and moans."
            "I'm being as relentless as I can be on Bree's pussy, actively trying to push her as far as I can."
            "She must be getting sore from the friction, as wet as she was when I began."
            "But still she shows no signs of begging me to stop, and so I press on with yet more gusto."
            "In the end, Bree's clinging to me, almost as though the only torture worse than going on would be to suddenly stop dead."
            "The latter of which might soon be the only option though, as I can already feel myself cumming."
            if not CONDOM:
                menu:
                    "cum inside":
                        show bree miss fuck arm orgasm
                        "There's nothing I can do to stop myself from cuming, long and hard."
                        show bree miss fuck arm ahegao cuminside
                        bree.say "Ah...ah...[mike.name]!"
                        "Bree begins to quiver and shake, her own orgasm taking hold of her."
                        "I feel the muscles inside of her pussy clamp down on me, holding me inside of her."
                        "It's hard to reconcile what she's doing with the look on her face right now."
                        "Which is showing the strangest combination of ecstasy and concern."
                        hide bree
                        show bree miss
                        "Once she finally releases me, Bree pulls herself up on her elbows and a little away from where I'm lying."
                        "The look on her face reminds me of one of those classical oil paintings, in which someone's been mortally wounded and lies dying."
                        "It's only when I follow her gaze down and see the sheer amount of glistening cum that's oozing out of her that I finally understand."
                        bree.say "That quite something..."
                        if not bree.get_flag_value("pill"):
                            bree.say "But did you have to...cum inside?"
                            menu:
                                "Not sorry!":
                                    mike.say "The way I felt, I was never going to pull out of you!"
                                    "I shake my head at her."
                                    mike.say "Do you have a problem with that?"
                                    "I know I sound like an asshole here - but she did tell me that she'd do whatever I wanted."
                                    if bree.love >= 75:
                                        if not bree.is_sex_slave:
                                            bree.say "Oh...okay, [mike.name]...so long as you're happy, so am I..."
                                        else:
                                            bree.say "Oh...okay, Master...so long as you're happy, so am I..."
                                        "I can tell that she's not, but as long as she's trying to hide it, I win."
                                    else:
                                        show bree naked angry
                                        bree.say "I...I have to...I have to go - now!"
                                        "Bree's on her feet and out of the room before I can say a word."
                                        "Was it something I said?"
                                "Sorry...":
                                    mike.say "God, I'm so sorry, Bree."
                                    mike.say "I guess I just got so caught up in the moment I was swept away..."
                                    "Bree's clearly unhappy with the way things turned out here."
                                    "But there's something else on her mind, something I can't quite put my finger on."
                                    bree.say "Ah, I suppose it can't be helped now."
                                    bree.say "But you have to promise me that you'll use a condom next time, okay?"
                                    bree.say "We can't take that risk every time."
                                    "I'm a little hesitant to snuggle closer to her after that, for fear of her still being mad."
                                    "But Bree soon puts my fears to rest by pulling my arm around her and placing herself firmly in my embrace."
                    "Cum outside":
                        hide bree
                        show bree miss dickout arm
                        "I pull out just the moment before I cum."
                        "Beneath me, Bree moans in unconscious disappointment at her now empty pussy."
                        show bree miss dickout arm cumshot
                        "I hardly notice her reaction, as I release a stream of warm cum onto her slick breasts, which runs around her nipples and onto her sweat-covered belly below."
                        hide bree
                        show bree miss dickout arm bellycum
                        "Bree looks seriously fucked, in every sense of the word."
                        "But I'm guessing a degree of the delight that I can see in her eyes is on account of me not cuming inside her unprotected."
                        "Still slippery and wet from everything that's been showered over her, she snakes into my arms and nestles there happily."
            else:
                show bree miss fuck arm orgasm
                "I keep myself firmly inside of Bree as I cum, feeling oddly thankful for the condom that lets me do so without fear of the consequences."
                if not bree.is_sex_slave:
                    bree.say "Oh god...[mike.name]...I'm going to cum!"
                else:
                    bree.say "Oh god...Master...I'm going to cum!"
                "And then she does, her pussy clamping down on me like a man-trap as she shakes and quivers helplessly."
                "I push into her as best I can, even with my cock already losing its stiffness, trying to give her all that I can."
                "I carefully strip the condom off of my dick, taking care to catch as much of the cum as I can in the top as I do so."
                "Holding it in one hand, I beckon Bree to come closer from where she's lying in a sweaty mess upon the bed."
                "I gently open her mouth, and then tip up the condom so that the contents drizzle onto her tongue."
                "Bree swallows the dregs of my cum without complaint, even taking the time to lick her lips to ensure she's captured every last drop."
                "And in so short of a time after that crazy exertion and tumult, Bree's wrapped in my arms as still as if she were sleeping."
    hide bree
    scene bg bedroom1
    show bree naked
    if not bree.is_sex_slave:
        bree.say "[mike.name], can I... Can I please spend the night?"
    else:
        bree.say "Master, can I... Can I please spend the night?"
    menu:
        "No":
            mike.say "No, you shouldn't; I have to get up early tomorrow,"
            "The sex was beyond incredible."
            "Frowning a little, Bree straightens and collects her clothes in silence."
            bree.say "That's OK, sleep well!"
            "She then grins at me, before leaving."
        "Yes":
            mike.say "Of course you can."
            "I catch a brief moment of joy flash across her face, before she pulls me into a hug, nuzzling into me once again."
            bree.say "Thank you..."
            "I'm not sure why she seems so happy about this, but it looks like I picked the right answer."
            if not bree.is_sex_slave:
                bree.say "Sleep well, [mike.name]."
                mike.say "You too."
            else:
                bree.say "Sleep well, Master."
                mike.say "You too my cute little slave."
            "We both cuddle in silence, drifting off to sleep in each others arms."
    $ renpy.end_replay()

label gal_bree_event_bowsette:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bedroom2"

    scene bg secondfloor
    bree.say "Hey, [mike.name]..."
    "The voice comes from Bree's room, but sounds off somehow."
    mike.say "Bree?"
    bree.say "Um, can you come in please?"
    "It's definitely Bree, but it sounds as though she's trying to sound gruff for some reason."
    "Curious, I drop what I was doing and enter the room."
    scene bg bedroom2
    show bree bowsette joke
    bree.say "So, What do you think?"
    "She's dressed in cosplay consisting of horns, a cute little crown, cuffs and a long, green tail."
    "Are those... spiked false teeth as well?"
    "I recognise the character near instantly and can't help but grin at the sight."
    "Bree blushes, struggling to make eye contact, but when I don't say anything she takes a moment to resolve herself, and speaks."
    bree.say "You dare enter the realm of the king of the Koopas?"
    "The gruff voice is back, heavier now, and she strikes a pose, baring her 'claws'. Black fake nails in reality of course."
    mike.say "Bree, what are you doing?"
    "With a giggle, seemingly brought on by the drop in tension, Bree drops the pose and scratches the back of her head awkwardly."
    show bree bowsette happy
    bree.say "I heard you talking about Bowsette the other day, I thought you'd like it..."
    mike.say "You did this for me?"
    bree.say "Well, Yeah, I thought you might think it was cute,?"
    "She seems to be fishing for something, but I don't mind. After the effort that clearly went into the costume she deserves the praise."
    mike.say "Bree, it's adorable."
    show bree bowsette blush
    bree.say "I'm so glad you think so!"
    "My approval seems to have raised her spirits, her smile covers most of her face by now."
    "I take a step closer and lean in, inspecting the costume closely."
    mike.say "This is really well made you know, you've got some real talent."
    "I can't see her face, but I'm positive how close my face is to her neck is embarrassing her as I look at the collar."
    bree.say "You really think so?"
    mike.say "Oh yeah, I'll try not to ruin it as I rip it off you."
    bree.say "Wa-"
    "Before she has a chance to object, or even question me, I push myself into her, latching my lips around her neck and littering it with kisses."
    "She stumbles backwards but I stay latched on, pressing her against the wall as she tries to catch her breath."
    "I wait for her to object, but instead I'm rewarded by a quiet little moan, as cute as it is arousing."
    "I pull my head back, but keep pressed against her, staring into her eyes as my hands travel further down her costume, fumbling with but eventually unhooking her skirt."
    "As it falls to the floor with a barely audible thump, she gives the slightest of nods, encouraging me to proceed, but I have something better in mind."
    mike.say "Aren't you going to stop me, oh big strong king?"
    bree.say "N-no fair!"
    "She whines, closing her eyes as my now free hands begin groping her through the skintight latex."
    "There's a moment of silence but it seems she got what I was hinting at as she forces herself to speak again in the cute, gruff voice she put on."
    bree.say "I-I'll have to endure it until I can return to normal!"
    mike.say "Well I hope that never happens, you're way hotter now, {i}Queen{/i} Koopa."
    "I hear another gasp as one of my hands begins rubbing her front through the suit, massaging her with just a single finger."
    mike.say "Come on Bowsette, let's draw you out of your shell."
    "The hand groping her ass began under her suit, making more direct contact now, and discovering an interesting secret about the outfit."
    mike.say "Oh, so you aren't wearing anything under here?"
    bree.say "O-of course not, It would have ruined the outfit,"
    mike.say "I'd have thought you'd at least have had a belt for the tail. I'm surprised they make butt plugs like this, more so that you own one."
    "I catch her eyes widen, then shut tight. I continue fondling her as I lean in closer, practically touching her ear."
    mike.say "So what do you say, does the queen want her knight to finish the job?"
    "I'm not even sure what Bowser's knight would be, those skeleton Koopa troopers? Bah, semantics."
    bree.say "Y-Yes. Your queen commands you,?"
    "She seems to be struggling to keep up the persona, she wasn't great at it to begin with to be honest, but that just made the whole thing cuter."
    "Her voice is shaky and she keeps gasping for air as I press down harder on her slit, doing it sporadically enough she can never quite prepare herself."
    "I grasp her waist, mostly to steady her as I fear without the wall or myself she'd simply topple over with how weak her knees seem, then toss her onto the bed."
    show bree miss bowsette breebedroom dressed
    "She lands softly enough, rolling over once, then looking up to me with a mixture of fear, anticipation, and arousal in her eyes."
    mike.say "Anything for my queen."
    "I step closer as she shuffles in place, preparing for my arrival, slowly spreading her legs wide."
    "I watch her and she watches me. I revel in her submission for a moment, before unzipping my pants, my cock springing out into the open air, already fully erect."
    "I spot her breath catch in her throat, and gaze drop to my member."
    bree.say "I didn't know you'd like it this much,"
    mike.say "Let me show you just how much I enjoy it."
    show bree miss bowsette breebedroom dickout dressed
    "I let her lie in anticipation as I remove the rest of my clothes, feeling her prying eyes the entire time."
    mike.say "Ready, my queen?"
    bree.say "C-Come, Sir knight, I'm tired of waiting..."
    hide bree
    show bree miss bowsette breebedroom fuck dressed
    "I clamber onto the bed, just as tired of the build up as her, almost ripping her costume as I grabbed the thin strip covering her pussy and tore it to the side."
    "Now, with nothing in my way, I eagerly plunge my rod into her waiting hole, it being already soaking wet."
    "I'm well acquainted with Bree's body by now, and the roleplay only makes things even more exciting, even if she's not the best at it."
    "The effort she's putting in despite how hard it is for her is why it's so special."
    show bree miss bowsette breebedroom fuck orgasm dressed
    bree.say "Ahh,! Ahh,! I-, Ahh!"
    "Her moans fill the room, that and the sound of my crotch slapping against hers."
    "One of her hands reaches up for her crown as a particularly rough thrust on my part almost knocks it off her head."
    "I build up my speed as a reward for her devotion to the outfit."
    mike.say "How are you enjoying my pipe, Bowsette?!"
    "I know the puns are awful but I get a weird sort of sick glee out of them nevertheless."
    bree.say "S-So good! Y-you're a l-loyal knight!"
    mike.say "You make a better slut than a queen!"
    bree.say "Ah! Y-Yes [mike.name]! I-I'm a slutty turtle!"
    mike.say "Cum for me, you slut!"
    hide bree
    show bree miss bowsette breebedroom cumshot arm ahegao dressed
    "I reach over and grasp her horns, not sure how they're attached still, but they give me the leverage to give her several last, powerful thrusts."
    "I feel her convulse, I watch her body shake and eyes roll backwards as her pussy clamps around my cock almost painfully tight."
    "The sight and sensation drives me over the edge in return, gleefully pumping my seed inside her as she makes her final attempts to milk me dry."
    hide bree
    show bree miss bowsette breebedroom dickout cuminside ahegao dressed
    "Ectasy overcomes us as our respective orgasms begin dying down,leaving me to collapse onto the bed besides her."
    hide bree
    show bree miss bowsette breebedroom base dressed
    "Exhausted, we each lay there for a few moments, panting and letting the sweat clinging to our bodies dissipate."
    "Eventually, I speak."
    mike.say "You need to dress up more often now, you know."
    "My eyes are closed, but I hear her laugh, then feel her lips delicately plant a kiss on my cheek."
    bree.say "I don't know, You really did a number on this suit, [mike.name]..."
    "I grin, but don't say more, and neither does she. We both just enjoy the moment, led besides each other, still bathing in the afterglow of sex."
    "I don't exactly know how much time passes, but inevitably I'm reminded that a world exists outside of the room, and I should get out of bed."
    "Bree seems almost disappointed when I look back over to her, but when she realises I'm staring she forces a grin."
    bree.say "I'll um, like, see if you actually ripped this and get to fixing it, I guess."
    mike.say "Heh, sounds like a plan. Can't wait to see what you dress up as next."
    "I lean over and place a kiss on her lips, which she reciprocates in kind."
    "Then, we each say our farewells and, after getting dressed of course, I'm on my way."
    $ renpy.end_replay()

label gal_bree_pool_throat:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "pool"

    scene pool_day
    "Nothing like a relaxing swim by the pool, I say."
    "The sun is shining, there’s no more work to do for awhile."
    "All is good."
    "While I’m getting in my few laps, the door opens up, and out steps Bree."
    show bree swimsuit
    "She’s dressed in a bikini that clings tightly to her body."
    bree.say "Heeey, [mike.name]! Enjoying the weather, too, huh?"
    mike.say "Hey, Bree. You getting in?"
    bree.say "Maybe! I just felt like I should step outside for once, you know, get some air."
    mike.say "Sounds good to me, it's as nice a day as any. Besides, I can't picture a better view."
    show bree swimsuit blush
    bree.say "Hehe, thanks [mike.name]~."
    bree.say "You're really nice sometimes, you know?"
    bree.say "I don't know though, like I've never liked being out in public dressed like this, you know?"
    mike.say "Well it isn't like anyone can see you except me, we're too high up."
    mike.say "Besides, I've already seen everything before."
    "I smirk as Bree gasps playfully, feigning outrage for a few seconds, before giggling with a few shades of rose on her cheeks."
    bree.say "See, this is what I mean, you're always so nice to me for some reason."
    bree.say "I'm not like, complaining or anything It's nice."
    "I smile at her, and she smiles back, then sets up her towel by the side of the pool and lies down."
    bree.say "I am pretty tired though."
    bree.say "Maybe I won't swim, just lie here for a while and do nothing."
    mike.say "Sounds productive."
    bree.say "Heh I'm uh, not very productive..."
    "I consider teasing her for a moment, but I detect a hint of sadness in her tone."
    "I'm not sure why, so I don't push it just in case."
    "Instead I swim over to her, resting by the side of the pool and examining her while she can't see me doing so."
    "Really, I haven't seen her in a swimsuit so close before."
    "I've seen her with plenty less, of course, but still."
    "There's just something about it that makes it titillating, even though it technically covers all the naughty bits."
    "I hope the water will hide my growing erection."
    show bree swimsuit
    bree.say "Hey, [mike.name]?"
    mike.say "Yeah?"
    bree.say "You went quiet, I was just making sure you were still there."
    mike.say "Heh, yeah I'm right here, I wouldn't just abandon you."
    bree.say "...Thank you."
    "She opens her eyes and cranes her head towards me, her grin not her usual but instead that cute little one she gave sometimes."
    "The smaller one, the one that's more genuine than cheerful. The one that makes my heart skip a beat."
    "I can't help but smile back. Leaning over, I plant a soft kiss on her forehead, before beginning to lightly stroke her hair."
    "We stay like that for a little while in silence, before I speak."
    mike.say "Hey, Bree?"
    bree.say "Hmm?"
    "She looks up to me, opening her eyes and raising an eyebrow, clearly wondering what I wanted."
    mike.say "I know I said it before, but seeing you in a swimsuit? Really something to behold."
    "She giggles and begins playing with a strand of her hair, back to her usual trademark grin."
    mike.say "No, I mean it. I know I've seen you with less, but there's really something special about you like this."
    "She doesn't giggle at this. Not because she doesn't like it, but because she's started to pick up on the underlining lust in my voice."
    show bree swimsuit blush
    bree.say "Really?"
    mike.say "Yeah, really."
    bree.say "Well You aren't that bad yourself."
    "There's something else in her gaze now, something I've felt since she walked out of the house."
    "Slowly, I lean over and meet her lips with my own, and what starts as an innocent peck quickly turns into a deep embrace."
    "I stand at my full height, practically looming over her and not only pulling her in closer, but shifting her around as well."
    "She lets me position her at my will, content to let me lead as per usual."
    "Soon, her head is just by the pool while her body stretches towards the house, and now that it's out of the water, she very quickly notices my bulge."
    "I feel like I've done a good job getting across my intentions, so I don't pause to ask for permission as I pull back, breaking the kiss, and shove my shorts down in one movement."
    "Her eyes widen as she sees my rod, but I don't give her much chance to prepare herself."
    "Before she can react, I grab her by the shoulders, pushing myself forwards into her throat."
    show bree pool oral
    "She squeals, her mouth now full of my chlorine cock."
    "Her heels dig into her towel as she rolls about, so I give her a brief respite, pulling back to give her a chance to breathe."
    "After a few seconds, I thrust again."
    "Her hair spreads out as it dips into the water, her face tilted all the way back with her forehead soaking in sweat and the liquid from the pool itself."
    show bree pool oral pain b
    "This gives my dick a straight shot down her mouth and into her throat."
    show bree pool oral a
    "I slowly build up speed, letting her get more used to the intrusion, but my lust begins to get the better of me, and soon enough I'm going as fast as my hips can manage."
    "Her squeals drive me forward as I push myself deeper into that uncharted territory, my hands gripping onto her shoulders and her neck as the bulge in her throat is evidence that I’m filling her up."
    show bree pool oral b throat pain
    "She grabs my sides, squeezing me tightly. Her body remains tense as I block her airway with my dick."
    show bree pool oral a
    mike.say "I'm close now!"
    "I tell her less as a warning, more as an assurance that she'll be back to breathing normally again soon."
    show bree pool oral b throat fx
    "She lets out an affirmative squeal, scratching along my sides."
    show bree pool oral a throat
    "Her suit stains with the wetness that I’m giving her."
    show bree pool oral b throat fx
    "Through the struggle I can see on her face she's getting some sort of enjoyment out of this, that it isn't entirely one sided."
    show bree pool oral a throat
    "Soon enough, I throw my head back, letting out a pleased groan as I shoot off into her."
    show bree pool oral b cum
    "Unfortunately, some of my sperm spits out of her mouth, trailing down towards her nose and her eyes and dripping into the pool."
    show bree swimsuit
    "When I pool back, she coughs, more of the jizz staining the pool."
    "She rubs her throat, groaning as she sits herself up, coughing and spluttering as she tries to get her voice back."
    "But I wrap my arms around her and she gasps, looking over her shoulder in surprise."
    bree.say "Aaah, [mike.name]!?"
    "Her voice is harsh and hoarse voice, but she’s interrupted before she can say anything else, falling into the water with me."
    "She eventually comes back up, looking down over herself, soaked, yet washed of my spunk."
    bree.say "...My throat hurts..."
    "I grin at her and we make eye contact, which is enough for her to giggle and smile in return."
    mike.say "Yeah, guess I could have been more gentle, but where's the fun in that?"
    "She blushes and giggles again, shrugging her shoulders in an exaggerated manner."
    show bree swimsuit blush
    bree.say "Well, I didn't like, hate it..."
    mike.say "I, for one, thoroughly enjoyed it."
    "She smiles, leans in, and pecks me on the cheek. Then splashes me."
    "I'm caught off guard and are left spluttering as Bree attempts to escape without recompense, but I quickly grab her leg and drag her back as she squeals."
    $ renpy.end_replay()

label gal_bree_fuck_bathroom:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bathroom"
    scene bg bathroom
    show bree naked
    "I pull the shower-curtain aside and step in behind her, the first thing Bree knows about it is the sensation of my cock against her backside."
    "She lets out a yelp of surprise, throwing her arms up and allowing me to step forwards and wrap my arms around her."
    mike.say "Surprise, Bree!"
    bree.say "Oh, [mike.name] - you scared the life out of me!"
    "She's leaning back into me by now, letting me take a little of her weight."
    mike.say "I'm sorry, Bree...would you like me to get out of your hair?"
    "I run my hands over her thighs as I say this, letting her feel my dick up against her buttocks."
    "She lets out a chuckle, and I feel her reach around to stroke my cock."
    bree.say "No...you're here now, so you might as well stay and let me help you get cleaned up!"
    show bree showersex wet
    if bree.is_visibly_pregnant:
        "Aware of just how delicate Bree's condition is right now, I loop one arm under hers to hold her up."
        "The other I use to reach around and cradle her belly so that I can support her and make sure she won't slip while we make love."
        "Though she's bent like a bow, I move my legs and abdomen to bring my cock into a position where I can find my way into Bree."
        "I enter her slowly and with infinite care, caressing her swollen belly as she sinks onto me."
    elif bree.is_collared:
        "I'm more than ready to have my way with Bree by now, and she needs to be taken in hand to make that happen."
        "I seize her arms with one of my own and grab hold of her collar firmly with the other."
        "Forced against the wall, breasts and belly pressed to the tiles, Bree yelps as she feels me searching for her pussy."
        "Almost as soon as I find it, I thrust myself into her, enjoying the sounds that she makes as I do so."
    else:
        "I can already feel Bree slipping and sliding around thanks to the fact that we're both so wet from the shower."
        "Not wanting to be chasing her around like a bar of slick soap, I put my arms under hers and pin them against my chest."
        "At the same time, I push my groin forwards, lifting her just enough to make it easier for my cock to snake between her legs and find her pussy."
        "Pushing myself as deep into her as I can go, Bree's belly and breasts are pressed up against the tiled wall."
    "The warmth of the water and the steam rising around us seems to make the act all the more intense and enjoyable."
    "I settle into a steady rhythm that Bree mirrors, meaning that we both move as one, our bodies taking and giving in almost equal measures."
    "Bree has her head thrown back by now, resting on my shoulder and sending her hair falling down my back."
    "I can feel the water running through it, turning her locks into heavy tendrils, as it flows like a river through it."
    "Bree's legs twine with my own, as though she's trying to climb upwards and let me come yet further into her."
    "I want to pick her up, but there's nowhere to go but up against the wall, and she's already almost pressed too close to it."
    "So instead I redouble the intensity of my thrusts, making Bree keep up as even as she begins to pant quite dramatically."
    "I can't blame her for that - the heat in the shower is starting to become almost overwhelming."
    "We've been kept from realising this by the fact that, as much as we might be sweating right now, the water is just washing it straight away."
    "I begin to feel Bree's muscles getting weaker with each moment that passes, as if the heat is leaching her strength away."
    "More and more I start to find myself supporting her, rather than simply holding onto her."
    "And I can't help worrying that she will pass out if I don't do something sooner, rather than later."
    show bree showersex wet speed
    menu:
        "Cum inside":
            "I can feel myself getting overcome by the heat in the exact same way as Bree."
            "And I realise that, if I up the pace now, I can maybe cum before I have to admit defeat and carry her out of the shower in a dead faint."
            bree.say "[mike.name]...I'm feeling...feeling light-headed!"
            "I try to pretend like I can't hear Bree's warning, instead keeping myself going the whole time."
            bree.say "Please...[mike.name]...I can see weird shit flashing...before my...eyes!"
            "It's perhaps a second after this last plea that I cum."
            "Even though she's out of it, Bree feels the full force of the orgasm."
            "For a moment, she seems to go limp in my arms and I'm convinced that she's passed out."
            "But then she shudders and manages to support some of her own weight once more."
    "Bree shudders and looks around her, as if not sure how she came to be so disoriented in the middle of the bathroom."
    scene bg bathroom
    show bree naked blush
    bree.say "Oooh, [mike.name]...I feel so dizzy - what happened?"
    mike.say "You blacked out for a couple of seconds back there, Bree."
    mike.say "I only just managed to catch you in time, otherwise you could have had a nasty fall!"
    "Well, if she doesn't recall my rather selfish efforts to cum before she passed out, I'm not going to be the one to remind her."
    "Bree shakes her head, clearly still feeling the effects of being overcome by the heat."
    bree.say "Maybe next time, we should think about the benefits of taking a COLD shower, yeah?"
    "I shrug and nod in agreement, just happy not to have been caught out putting my own orgasm before Bree's bodily well-being."
    $ renpy.end_replay()

label gal_bree_masturbation:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bedroom2"
    scene bg bedroom2

    "I'm only on my hands and knees because I dropped my phone, and I only dropped my phone because I tripped over my own feet."
    "And it's not my fault that I just happened to do all of this in the corridor outside of Bree's bedroom door either."
    "My honest intention is to do nothing more than scoop it up and get back to my feet."
    "But then I hear a sound coming from the other side of the door and realise how close I am to the keyhole."
    "I guess curiosity just gets the better of me, and before I know it, I'm kneeling in from of the door."
    "Putting my eye to the keyhole, I get a pretty good view of Bree's bedroom."
    "Although I quickly forget about everything else as soon as I see what's happening on the bed."
    "It's no great surprise to find out that the person laid upon the bed is Bree herself."
    "But the fact that she's currently naked and in the middle of doing something rather intimate is enough to instantly root me to the spot."
    "Bree's reclining on her side, her legs pulled up so as to better spread her thighs and expose what lies between them."
    "It would be pretty obvious what she's up to, even if I couldn't see what's going on between her legs right now."
    "The flushed colour of her face and the intense sounds she's making would be more than enough to give it away."
    "I'd guess that I've stumbled upon Bree just as she's building towards the climax of a pretty intense session of pleasing herself."
    menu:
        "Fingering":
            show bree mast finger
            "As her fingers move quickly, stroking the visibly wet lips of her pussy, I can already hear her panting getting heavier by the second."
            "Compelled to stay right where I am and watch, I can't help wishing that I'd arrived sooner and seen more of what she did to get herself here."
            "I can't see any trace of toys or other means of getting herself off lying around within easy reach on the bed."
            "So it seems most likely that Bree's managed to get this far with only her own fingers and the power of her imagination."
            "I have to admit that, while I'm pretty into the idea of toys in the bedroom, it's quite a turn on to think she can get this worked up with no help whatsoever."
            "While one of her hand is playing with her pussy, the other busies itself by squeezing at the closest breast."
            "For a moment, I find my attention dragged away from the more obvious draw of the first hand, watching the movements of the second."
            "Bree massages her breast as if hoping to somehow release the tension evident in her quivering body."
            "But at the same time, Bree's fingertips twist and pinch at her nipple."
            "And this seems to have the opposite effect, only making her moan with ever more intensity than before."
        "Dildo":
            show bree mast finger
            "As her fingers move quickly, stroking the visibly wet lips of her pussy, I can already hear her panting getting heavier by the second."
            "Compelled to stay right where I am and watch, I can't help wishing that I'd arrived sooner and seen more of what she did to get herself here."
            hide bree
            show bree mast small
            "A slippery, slithering sound alerts me to just what Bree's free hand is doing, as she produces a lubed-up dildo from somewhere amongst the sheets."
            "The folds of her pussy are already slick, and the dildo begins to sink between the lips almost the moment she begins to push it inside of her."
            "I'm almost as amazed at the sound that it makes as the sight of it, squeaking and squelching like rubber against rubber."
            "And accompanied by the moans that Bree starts to make as she works the dildo in and out of herself, it's something I can't help but watch in fascination."
            "I never thought that I'd envy a plastic cock so much, but the sight of what she's doing to that thing is making me pine for the same treatment."
            "All of the passion and pleasure that Bree's stirring inside of herself is being expressed by what she's doing with the dildo."
            "I wish so much that it was my own cock inside of her right now that it almost hurts to keep on watching."
            "But there's no way that I'm going to miss out on seeing more because I'm jealous of a sex-toy!"
        "Dildo - Anal":
            show bree mast finger
            "As her fingers move quickly, stroking the visibly wet lips of her pussy, I can already hear her panting getting heavier by the second."
            "Compelled to stay right where I am and watch, I can't help wishing that I'd arrived sooner and seen more of what she did to get herself here."
            "A slippery, slithering sound alerts me to just what Bree's free hand is doing, as she produces a lubed-up dildo from somewhere amongst the sheets."
            "For a moment, I fully expect her to use the hand already working her pussy to part them, so that she can push the dildo inside."
            hide bree
            show bree mast ass small
            "But then she surprises me by reaching around and actually beginning to shove the entire thing between her buttocks."
            "Though the angle from which I'm watching means I can't see the dildo go on, I can certainly hear the sucking, squelching sound as it does so."
            "And every inch of its progress is written on Bree's face, as she grimaces and moans at the sensation of it parting the muscles of her backside."
            "The deeper the toy goes, the more intensely she grimaces in delightful pain and rubs yet harder at her already tingling pussy."
            "By the time Bree's managed to work it in so deep that her fingers are touching her buttocks, there are actual tears welling in the corner of her eyes."
            "I never thought that I'd envy a plastic cock so much, but the sight of what she's doing to that thing is making me pine for the same treatment."
            "All of the passion and pleasure that Bree's stirring inside of herself is being expressed by what she's doing with the dildo."
        "Dildo - Mouth":
            show bree mast finger
            "As her fingers move quickly, stroking the visibly wet lips of her pussy, I can already hear her panting getting heavier by the second."
            "Compelled to stay right where I am and watch, I can't help wishing that I'd arrived sooner and seen more of what she did to get herself here."
            hide bree
            show bree mast mouth small
            "With her free hand, Bree holds a sizable dildo up to her lips, licking and caressing the tip with her tongue."
            "Every twitch and twinge that her playing with herself creates, the further into her mouth she seems compelled to push the toy."
            "I never thought that I'd envy a plastic cock so much, but the sight of what she's doing to that thing is making me pine for the same treatment."
            "All of the passion and pleasure that Bree's stirring inside of herself is being expressed by what she's doing with the dildo."
            "By now she's taking more than half of it into her mouth with each thrust, moaning as she pushes her fingers into herself at the same time."
            "The fact that the sounds she's making are muffled by the dildo in her mouth only seems to make them that much more compelling too."
            "Still rubbing the lips of her pussy, her thumb almost grinding into her clit, Bree almost pushes the dildo so far in that she's deep-throating it."
            "Part of me's worried that she's going to choke, but another is willing her on to see just how much she can swallow."
    hide bree
    show bree mast finger
    "I watch as Bree bites her lip so hard that I expect to see her teeth draw blood."
    "And then she begins to roll her head, the locks of her long, blonde hair already becoming heavy ringlets thanks to the sweat upon her skin."
    "While I know that she's simply reacting to the pleasure overtaking her body, this motion of the head still makes Bree appear to be almost delirious."
    "Once her head has been cast back, she seems to recline yet further, giving me a better view of her below the neck."
    "Now that I have almost the whole length of Bree's form spread out before me, it's hard to stifle the urge begin panting in sympathy."
    "Thinking that she's alone and unseen, she holds nothing back and does whatever it takes to reach her climax."
    "A part of me has to fight the urge to slip a hand into my own pants and copy her example, the sight of her is getting me that hot."
    "But when she finally cums, I can only watch as Bree collapses onto her back."
    "She draws her legs up and curls into a foetal position on the bed, one hand still buried between her thighs."
    "As she falls silent, wrapped in her soaked sheets, I slowly become aware of my own heavy breathing as the only thing that I can still hear around me."
    "Even though she seems to be dead to the world, I'm nevertheless terrified of Bree's hearing me."
    "And so I hurry back to my room, still hunched over from the effects that my peeping on her has had on my body."
    $ renpy.end_replay()

label gal_bree_shower_BJ:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bathroom"
    scene bg bathroom

    "I'm in so much of a state of relaxation that I hardly notice the sound of the bathroom door opening and someone slipping inside."
    "Normally I'd be pretty attentive to the fact that I've been joined in the middle of a shower like that."
    "But I feel so sleepy and relaxed by now that I just assume it's either Sasha or Bree nipping into the bathroom for some unknown reason and hoping not to be caught in the act."
    "Whoever it is and whatever they're after, I simply decide that, so long as they don't make the fatal error of flushing the toilet, they can do as they please."
    "This means that when I hear the sound of tapping at the glass of the door to the shower cubicle, I yelp and almost jump out of my skin."
    "That kind of a reaction would be embarrassing in of itself in any other circumstances."
    "But as I'm standing inside a shower that's raining water down on me, I instantly find myself slipping and sliding around on the floor, trying to brace myself against equally slippery walls."
    "I don't know if my unexpected visitor was always intent upon making their presence known to me and then letting themselves into the shower, or if apparent state of disorientation sees them coming it my aid."
    show bree naked
    "Either way, almost the same moment that I manage to stop myself slipping and suffering an unpleasant fall, Bree's head appears around the shower door."
    "At the sight of her, I begin to open my mouth, intending to say something that probably won't adequately explain why I just freaked out."
    "But Bree instantly puts a finger to her lips, telling me to keep quiet and waves me back with her other hand."
    "While our shower's not exactly huge, there's still enough room for me to flatten my back against the wall and allow her to step inside comfortably."
    "Only Bree pauses before she does this, letting me see her shoulder her way out of the robe she's wearing and let it fall to the floor."
    "Underneath she's completely naked, the crack of an opening in the shower door enough for me to know that my eyes aren't deceiving me."
    "The effect of sight is enough to ensure that my heart is racing even as she slides the door open just wide enough to step fully into the shower."
    "Even now that she's inside of the shower with me, still Bree doesn't as much as say a single word."
    "Instead she just stands there, letting the water run down her body and soak her hair so that it settles into heavy, honey-coloured locks."
    "I think that I'm beginning to understand a little of what this is all about, as I can't keep from staring at this stunning view of her naked body."
    "Bree's not saying a word because she wants to keep this little encounter between us based on nothing more than the sight of each other and the feelings this stirs inside of us."
    "And it's no great surprise that it's working - well, at least it is from where I'm standing."
    "Bree's doing nothing more suggestive than standing mere inches away from me whilst completely naked, and already I'm starting to stir."
    "As she watches my cock stiffen and begin to stand to attention with what looks like growing delight, I watch her expression just as closely."
    "This means that the more Bree looks at my cock with what can only be mounting anticipation, the more turned on I become in turn."
    "And in this way we seem to be feeding off of each other, becoming ever more aroused so long as neither of us breaks the cycle."
    "But all the same, when Bree finally does so, I can hardly say that it comes as any kind of disappointment."
    "Still keeping her silence, she bites her lip in anticipation and reaches out with one hand to take hold of my cock."
    "She holds it for a moment, and then begins to rub up and down the length of my shaft with a gentle, caressing touch."
    "The water that's constantly cascading over the both of us means that there's no need for any kind of lube."
    "And this also means that Bree can steadily increase the speed and the amount of pressure that she's applying too."
    show shower 2bj bree
    "Up until the very moment that she begins to sink down onto her knees, I had been thinking that I was getting a hand-job and would have been very glad of it."
    "But now I can see Bree's eyes focussing on the head of my cock, and the tip of her tongue sticking out from between her lips in anticipation."
    "And it seems as though I'm about to get far more than I could ever have expected."
    "Especially when all I wanted to begin with was a quick shower before bed!"
    show shower 2bj breemouth
    "I feel a shudder of pure pleasure pass through me as the sensation of Bree's lips and tongue fist caress the very tip of my cock."
    "She could spend as long as she wants doing just that, and I'd be perfectly satisfied."
    "But she apparently has other things in mind, as she takes a full third of my length into her mouth mere moments afterwards."
    "From there, she begins to bob her head back and forth, taking me by surprise with the vigour of her pace."
    "Her eyes are closed and her face shows nothing save for a devotion to the task at hand, cheeks puckering as she sucks as hard as she's able."
    "It's all that I can do to keep from closing my eyes too, from just letting the sensations that Bree's creating inside of me."
    "Instead I reach out and run my hands through her hair, gently holding the sides of her head as she moves."
    "I have no way of knowing if this tactile gesture has any effect whatsoever upon Bree."
    "But for me it's a means of grounding myself and adding another physical element to the experience."
    "All the same, she's taking me so deep now with every rhythmic motion of her head that it can't be long before I cum."
    "That I've lasted so long at all is baffling to me, as I was so weary to begin with that just standing up in the shower felt like a challenge."
    "Bree may have somehow managed to coax a hidden reserve of energy and stamina out of me with her attentions, but that can't last forever."
    hide shower 2bj
    show shower 2bj bree
    "She must feel the onset of my orgasm almost as clearly as I do myself, as she pulls back her head and frees my cock just in time."
    show shower 2bj bree shoot
    "Making no effort to get out of the way, she takes the entirety of my ejaculation full on and in the face."
    show shower 2bj bree facial
    "But all the same, there's only literal seconds to see the cum streaked across her face, as the water washes it away almost as quickly as it lands."
    "Bree remains kneeling in the shower, waiting patiently until the very last drop of evidence is carried down the drain as she's as clean as she was the moment she stepped into the shower to begin with."
    "And once she's spotless, she gets to her feet and lets herself out of the shower, still without uttering a single word."
    "Once Bree has left the bathroom, I can't help but think that it was probably for the best that she did remain silent throughout what she just did to me."
    "As it's a rare thing for a girl to leave a guy lost for words and not get mad when he actually is."
    $ renpy.end_replay()

label gal_bree_fuck_date_beach:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "beach"
    scene beach_day
    menu:
        "Is Bree wearing the sexy swimsuit?"
        "Yes":
            $ bree.set_flag("sexyswimsuit")
        "No":
            pass

    show bree
    "I watch as she reaches into her bag and pulls out a bottle of sun-cream, already shielding her eyes from the glaze of the rays beating down on us."
    menu:
        "Watch":
            "Bree squeezes a good-sized dollop of the greasy, white cream into the palm of her hand and begins to rub it up her arms."
            "The sound, the colour and the stuff being all over Bree's hands instantly puts me in mind of the most inappropriate things possible."
            "But then how can I be expected to think of literally anything else, especially when I'm sitting so close to her and watching every move she makes?"
            "Bree may well be conscientiously covering every inch of her exposed skin with a generous amount of cream for the sake of her health."
            "Though from my point of view it looks like nothing more than her deliberately oiling herself up in front of me."
            "I watch in rapt silence as her shoulders, chest and stomach all begin to glisten temptingly in the sun."
            "And then she'd moving on to her hips, thighs, calves and feet - enough to make a leg fetishist openly weep."
            "Once she's finally covered from head to toe, Bree lies back on her towel, the cream making her almost shimmer in the sunlight."
        "Help":
            mike.say "Hey, Bree - why don't you let me get that for you?"
            "Bree regards me with a raised eyebrow, clearly not believing that my motives are purely altruistic in nature."
            "But then she shrugs and gives me a languid smile, tossing the sun-cream to me so that I have to struggle to catch it."
            bree.say "Sure, why not?"
            bree.say "Get rubbing, [mike.name] - and don't skimp on the cream!"
            "I squeeze a generous amount of sun-cream onto the palm of my hand as Bree rolls obligingly onto her belly."
            "The temptation would be to go straight for her more than inviting buttocks."
            "But I manage to restrain myself enough to begin in the more sensible and less pervy staring point of Bree's shoulders and the nape of her neck."
            "Bree sighs and lets out appreciative oohs and aahs as I work the cream into her skin."
            "The noises she's making might sound perfectly innocent to any casual passer-by, but I know that she's deliberately teasing me the whole time."
            "This only gets worse as I make my way down her back and start working my way over her buttocks and lower."
            "By now Bree's sighs have almost turned into genuine moans of pleasure."
            "Clearly she's enjoying teasing me all the while I'm massaging the cream into parts of her body that are making me so hot under the collar - even though I'm not even wearing one."
            "By the time I've finished the job, Bree rolls onto her side and looks herself up and down, as if admiring the job I've done."
    "Bree chuckles at my quite obvious state of discomfort after what I've just been witness to."
    bree.say "[mike.name], are YOU feeling okay?"
    "She takes great amusement in turning my question from earlier around on me."
    bree.say "Maybe I could help you out by returning the favour?"
    bree.say "Is there something of yours that I could rub?"
    "As if her tone of voice wasn't enough to impress upon me the true meaning of her words, Bree reaches out and stokes my now painfully visible erection through my shorts."
    "I glance this way and that, my face making it clear how much I want to take her up on the offer, but noting the sheer number of other people around us on the beach."
    "Bree picks up on the source of my reluctance almost instantly, a knowing smile spreading across her face as she shakes her head."
    bree.say "Oh no, don't you worry about anyone seeing us."
    bree.say "Trust me - I know a place that's just perfect for what I have in mind!"
    mike.say "Erm, okay...if you say so."
    "Bree's smile grows even wider and becomes intriguingly mischirvous as she takes my hand and almost pulls me to my feet."
    "I hurry to follow as she leads me further up the beach and away from the shoreline, up to the point where the sand becomes dunes that are covered in long grass."
    "But rather than the dunes and the grass, I begin to see that Bree's actually making straight for a line of wooden beach-huts."
    "Once we reach them, Bree wastes no time in walking around the back of them and choosing a particular spot for what she intends to do."
    "Even without taking the time to really study all of the angles, I'm pretty certain that we won't be seen from here."
    "In fact, I'd guess that the only way someone could spot us would be to actually walk around the back in the same way we just did."
    "While I'm definitely intrigued as to just how Bree came to know about this place, I keep my interest to myself."
    "I can't think of a better way to ruin the moment and cheat myself out of something that promises to be enjoyable in the extreme by suddenly asking a load of awkward questions."
    "Instead I give Bree what I hope is an encouraging smile and allow her to back me up against the plank wall of the nearest beach-hut."
    "She takes hold of the waistband of my shorts, tugging them suddenly down so that my erection is pulled down and then released like a spring."
    show beach bj mike
    if bree.get_flag_value("sexyswimsuit"):
        show beach bj sexyswimsuit
    else:
        show beach bj swimsuit
    "Giggling at my expression of discomfort, Bree takes my cock in one hand and beings to stroke it whilst making the same kind of sound you might use to comfort a child in pain."
    "She keeps on stroking the shaft as she gets down onto her knees, the motion slowly turning into an ever more vigorous rubbing the whole time."
    "By now her soothing tones have taken on a distinctly more hungry, almost carnal tone."
    show beach bj blowjob
    "Bree surprises me then by almost making a lunge to bite at the head of my cock, seizing it between her teeth and encircling it with her tongue at the same time."
    "This level of intensity only increases as she starts to take me deeper into her mouth in what feel like mouthfuls being swallowed by a hungry animal."
    "I've never seen Bree like this before, certainly never felt her like this before."
    "It's almost as though she's doing this because she feels that she had something to prove."
    "But what that is and to whom she had to prove it, I have no idea."
    "She's certainly proving to me that she has a wild side, and I'm glad of the hut wall to support me, so intense is the feeling of her lips and tongue on my cock."
    "I can feel her starting to squeeze my balls now, just when I thought that there was nothing more she could do to ramp up the pressure."
    "I'm honestly trying to keep my mouth shut, biting at my lip when I want to be shouting out loud."
    "Instead I make to with balling one of my hands into a fist and pounding it against the planks of the wall, hoping that it's sturdy enough to take the abuse."
    "If she takes me any deeper now, I'll literally be in her throat!"
    "And that's the thought that breaks me and lets Bree know that I'm starting to cum."
    show beach bj handjob cum
    "Quickly and deliberately, she releases me from her mouth so that she can receive the full effect of the orgasm."
    "Rather than being caught off guard when the cum spatters across her face, Bree seems to relish the sensation, even opening her mouth to catch what she can of it."
    "I look down at her, still panting and exhausted as I let the wall do most of the work of keeping me on my feet."
    bree.say "I don't suppose you remembered to bring something for me to clean up with?"
    "Bree laughs as I shake my head, already beginning to lick at the cum on her lips as she does her best to make herself look presentable again."
    $ renpy.end_replay()

label gal_cassidy_fuck_date:
    call gallery_anonymous50000_setup_hero

    call gal_setup_cassidy

    $ game.room = "bedroom1"
    scene black

    "Lain" "This scene is a bit buggy, sometimes it ends without fully playing. I don't really think I can fix it but sometimes it plays fine depending on what you set the Love/Submission settings to."

    menu:
        "Is Cassidy your mistress or your pet?"
        "Mistress":
            $ cassidy.status = "mistress"
            menu:
                "Are you Cassidy's bitch or slave?"
                "Bitch":
                    $ cassidy.heroname =  'Bitch'
                "Slave":
                    $ cassidy.heroname =  'Slave'
        "Pet":
            $ cassidy.status = "pet"
    menu:
        "Set Cassidy's love:"
        "0":
            $ cassidy.love.val = 0
        "200":
            $ cassidy.love.max = 200
            $ cassidy.love.val = 200
    menu:
        "Set Cassidy's submission:"
        "0":
            $ cassidy.sub.val = 0
        "200":
            $ cassidy.sub.max = 200
            $ cassidy.sub.val = 200

    $ GALLERY_MODE = True

    if cassidy.status == "mistress":
        scene bg livingroom
        show cassidy
        cassidy.say "Wow, [mike.name], you have a good job. Why do you live...here? You could afford something really nice!"
        mike.say "Perhaps you overestimate how much I make."
        cassidy.say "Maybe. Whatever. Take me to your bedroom."
        scene bg bedroom1 with dissolve
        show cassidy
        menu:
            "Get on the bed":
                mike.say "Get on the bed."
                cassidy.say "Just who do you think is in charge here, [cassidy.heroname]?"
                mike.say "I, uh."
                cassidy.say "Yeah, it's not you."
            "What do you want me to do?":
                mike.say "What would you like me to do?"
        cassidy.say "Tonight I'll let you fuck my pussy, if you use a condom."
        menu:
            "Agree":
                call cassidy_missionary_pussy_dom
            "No":
                cassidy.say "Well, in that case..."
                call cassidy_dom_oral
    else:
        call cassidy_fuck_date_sub
    $ renpy.end_replay()

label gal_cassidy_first_dom:
    call gallery_anonymous50000_setup_hero

    call gal_setup_cassidy

    $ game.room = "personal"
    scene bg personal

    show cassidy normal
    cassidy.say "Now you've got two choices, Sweetie."
    cassidy.say "One, don't believe me, walk out of here, and prepare your ass for jail."
    cassidy.say "Or two, get down on your knees, kiss my feet, call my Mistress, and beg me to make this all go away for you."
    "I hesitate, but after a moment I nod and agree to her demands."
    cassidy.say "Good, good. Now, for a down payment on our little arrangement, I want you to strip out of your clothes."
    mike.say "What?"
    cassidy.say "None of that! No hesitating, no acting incredulous. Get out of your fucking clothes right now, bitch."
    "I grit my teeth but accede to her demand and start taking my clothes off."
    "First my shirt."
    "Then my pants."
    show cassidy happy
    "Finally my underwear."
    "Cassidy looks me up and down, approvingly."
    cassidy.say "Oh, I do like a man who's well hung. Now, get down on your knees."
    "I stand there for a moment."
    show cassidy angry
    cassidy.say "Now, bitch! And while you're down there, call me Mistress."
    "Fuck, this is actually starting to turn me on."
    "I get down on my knees, as asked. But I take my time about it."
    show cassidy normal
    cassidy.say "And? What else did I tell you to do?"
    mike.say "Call you Mistress."
    cassidy.say "Well?"
    mike.say "Yes, Mistress."
    cassidy.say "Good. Now I want you to jerk yourself off for me."
    mike.say "Wh--"
    cassidy.say "If you persist in that behavior, I'm going to have to really punish you. Do as you're told, bitch."
    "I sigh, and put my hand on my cock. It's only half erect, so it comes up fairly slowly."
    mike.say "It would help, if...it would help, Mistress, if you would maybe, give me a hand?"
    cassidy.say "Fuck that, I'm in charge here, you don't get to ask me for a handy."
    mike.say "I meant, maybe...give me something to look at? To help get its attention?"
    cassidy.say "I see. Well. Are you being a good boy?"
    mike.say "Yes, Mistress, I'm being a good boy!"
    show cassidy casual topless
    "Cassidy removes her top and casually casts it aside. Will this do?"
    "My cock immediately stiffens in my hand."
    mike.say "Yes, Mistress."
    cassidy.say "Sweetie, do better than that."
    mike.say "Yes, Mistress, thank you, Mistress. I love seeing your boobs, Mistress."
    "It's true. I do love seeing her boobs."
    show cassidy happy
    "And while I work my now fully erect cock, she watches with no small amount of lust. After a few moments if this, her hand goes under her skirt."
    "She starts to finger herself where I can't see."
    mike.say "Can I watch, Mistress?"
    cassidy.say "No. You have enough to go on."
    mike.say "Yes, Mistress. Thank you, Mistress."
    "After a few more strokes, pre-cum starts to leak out the tip, getting my fingers wet."
    "The extra wetness makes my cock slippery, which adds to the sensation. Almost unexpectedly, a big, thick burst of semen shoots out and hits the floor, near her feet."
    "Damn. I really wanted to get it up to her chest, but I wasn't fast enough."
    "Cassidy bends over, touches the glop of goo on the floor with her finger and touches it to her mouth."
    show cassidy casual topless wet
    "And where she pulled her hand out from under her skirt is quite wet."
    cassidy.say "Mmm. That's what I'm talking about."
    show cassidy normal
    cassidy.say "You may go."
    mike.say "That's it?"
    cassidy.say "Go. Now. Don't worry we'll talk again later."
    "I want to argue, but think better of it. Like it or not, she has my balls in her hands now. Literally and figuratively."
    $ renpy.end_replay()

label gal_cassidy_dom_oral:
    call gallery_anonymous50000_setup_hero

    call gal_setup_cassidy

    $ game.room = "personal"

    scene bg personal
    show cassidy casual normal
    cassidy.say "Well, hello again, Sweetie."
    mike.say "Hello, Cas--Mistress."
    cassidy.say "Oh very good, you caught yourself! I hope that means you'll be a quick learner."
    "I shrug."
    cassidy.say "So, how good are you with your tongue?"
    mike.say "What do you mean?"
    cassidy.say "You look like a dude who's licked a few pussies in your life. Are you any good at it?"
    mike.say "If I'm being strictly honest, I probably could use more practice."
    cassidy.say "Well then, let's do it."
    cassidy.say "Get over here and get down on your knees, [cassidy.heroname]!"
    menu:
        "Obey":
            "I do as I'm told without a word, walking right up to her and dropping to my knees."
            "I look up at her, expectantly."
        "Resist, playfully":
            "I smile, just slightly, but don't move."
            cassidy.say "Now, [cassidy.heroname], or do I have to punish you?"
            mike.say "Oooh, punishment? What're you going to do to me if I don't play nice?"
            cassidy.say "Are you looking for a spanking, Sweetie?"
            mike.say "Oh, you going to spank me?"
            cassidy.say "Would you rather get fired?"
            "I grin, and I figure I've pushed that one as far as I dare to. So I walk up to her--slowly--and put my hands on her hips."
            "Then I sink down to my knees and look up at her."
        "Resist, impudently":
            "I stand where I am. Maybe if I make this hard for her, she won't have any fun and will give up."
            cassidy.say "Now, [cassidy.heroname], or do I have to punish you?"
            mike.say "Really? You're going to punish me?"
            cassidy.say "Do you want to keep your job?"
            mike.say "Yes."
            show cassidy angry
            cassidy.say "Then get down on your fucking knees and do what you're fucking told."
            "I narrow my eyes and calculate just how far it's safe to push her. I decide this is far enough...for now."
            "So I walk up to her and sink to my knees, glaring at her the entire time."
    "Cassidy sits on my desk and hikes her skirt up around her hips, giving me a very close up view of her pussy."
    show cassidy lick
    "She puts her hands on the back of my head and pulls me roughly toward her. I have to put my hands on her thighs just to keep from losing my balance, but it also has the effect of pushing her legs further apart."
    "I have to close my eyes as she pushes me right in; my nose gets covered with her juices, and her pubes feel kind of funny across my cheeks and forehead."
    "Her thick, musty scent fills my nose. It's almost overpowering at first, but that sensation subsides in just a moment."
    "Since she seems to want to be in control, I let her. She moves my face up and down against her, and her soft pussy lips open up for me."
    cassidy.say "Use your tongue!"
    "I tighten my grip on her thighs and stick my tongue out. She's wet and ready, and I'm filled with her unique flavor."
    "I find her clitoris and focus the tip of my tongue there, pulling it between my lips and sucking on it, just for a second, before letting it go again."
    "She moans softly at that, her hands pushing me tighter into her. I repeat the motion, and her second moan is even louder."
    "While I go at her, I release my primary hand from her thigh and slide it underneath her, sliding in between her ass cheeks."
    "She yelps when I stink my finger into her anus, but doesn't stop me."
    "I continue to eat her out, while pushing my finger in first to one knuckle, then the other, careful to keep my fingernail from scraping her delicate flesh."
    "She lets out another gasp."
    cassidy.say "More. More, [cassidy.heroname]! {b}More!{/b}"
    "I can't really use my tongue any more, as she's pushing my head up and down with her hands, so it's all I can do just to keep everything in a good place, making sure I stimulate her clit when I can."
    cassidy.say "YES!!"
    "I push my finger all the way into her anus."
    show cassidy lick cum
    "And then she orgasms; if I thought she was wet before, this was almost like having a bucket of sticky goo thrown right in my face. It drips off me, staining my clothes and her thighs."
    "She lets go of me and I pull back so I can look up at her."
    mike.say "Wow."
    "Cassidy's chest heaves in mighty breaths while she looks down at me. Her face is an expression of pure delight."
    if cassidy.love < 120:
        cassidy.say "Fuck, [mike.name], you are just about the second best I've ever had."
        mike.say "{b}Second{/b} best?"
        "She winks at me."
        "Maybe you can work your way up to being all best."
    else:
        cassidy.say "Fuck, [mike.name], you are the best I've ever had. I'm going to keep you forever."
        cassidy.say "Oh God, maybe you can move in with me."
        mike.say "Maybe someday."
        "She smiles down at me, an expression filled with love and unexpected kindness."
    hide cassidy lick
    show cassidy normal wet bottomless
    "I stand up and work on cleaning her love juices off my face."
    cassidy.say "Oh that was so good. I can't wait to do that again!"
    $ renpy.end_replay()

label gal_emma_dream_02:
    call gallery_anonymous50000_setup_hero
    show bg black
    "I can feel the leather of the leash wrapped around my hand as her weight strains against it, pulling it tighter."
    "It's an effort to keep the whole thing taught, what with the collar around her neck being how she's attached to it."
    "But I feel that I've done this many times before, and so has she, so I'm not particularly worried about her being choked."
    show emma teaser sex
    "Well, any more than she likes to be, that is..."
    "If anything, she seems to be more eager to struggle and strain than I am to pull hard on the leash so that it chafes at her."
    "She's crouched down in front of me, on all fours and completely naked save for the collar and leash."
    "The only sound apart from the straining of the leather is the jingling of the bell that hangs around her neck."
    "That and the sound of our own breathing, coming heated and heavy as we build up to what comes next."
    "She glances over her shoulder at me, pale cheeks flushed with excitement and anticipation."
    "I can see that she's keen for me to begin, wanting to feel the sensation of me inside her with a true sense of urgency."
    "And thanks to the angle that she's crouched at, I don't even need to part her buttocks to find her pussy."
    "Instead I can already see it's pink lips as they glisten invitingly before me, letting me know that she's already slick in anticipation."
    "I could easily place my hands on her buttocks and push inside of her without her moving as much as an inch."
    "But with the leash still held firmly in my hand, I have other ideas as I begin to wrap ever more of it around my clenched fist."
    "I hear her breathing quicken as the shortening of the leash means she's forced to move backwards an inch at a time."
    "All it takes is for me to make sure that my stiff cock is poised at just the right height as she does so."
    "Soon she feels the sensation of the head, pressing against the lips of her pussy."
    "But I'm not about to allow her the luxury of pausing to prepare herself - not that she'd want me to either."
    "And so instead I keep winding in the leash still further, making her keep on going."
    "I hear her gasp in reaction to the way she's being forced to take me in at a pace she cannot predict."
    "There's little need to be anything other than gentle with her in order to push inside, as she's already plenty wet enough."
    "But the uncertainty and lack of control is making her excitable, which in turn is making me all the more determined."
    "Keeping as still as I can manage, I savour the sensation of feeling her as she's pulled onto my cock."
    "Her body twitches as the feelings her body is experiencing come upon her without preamble or warning."
    "At the same time she moans and cries out from the pleasure she's feeling, her motions making the bell hung from her collar tinkle away almost constantly."
    "Once I'm in as far as I can go, I hold myself rigid inside of her, simply enjoying the prolonged feeling of excitement this gives me."
    "The effect is only made that much better by the sight of her limbs beginning to twitch and her backside shaking as I do so."
    "Feeling just a little merciful, I begin to thrust in and out of her a few moments later."
    "She lets out a deep, throaty groan in relief and begins to move in sympathy, her cheeks becoming even more red with the enjoyment of it all."
    "Her auburn hair is plastered to her head, darkened by the sweat that soaks it."
    "She casts her head around, almost like an animal lowing for relief as she receives satisfaction for her desires."
    "And then she throws it back so that her hair is tossed aside and slaps heavily against her shoulders and the nape of her neck."
    "I feel her sweat splash against my naked chest, wondering at the fact that she could be so drenched thanks to what we're doing together."
    "The only response that I can even think of making is to try and fuck her yet harder, feeling my balls slap against her backside as I do so."
    "I see her reach up for the collar at her throat in response, holding onto it for a moment as if to seek release."
    "If she had a bit in her mouth right now, I have no doubt that she'd be champing at it."
    "But she seems to realise swiftly that none will come from doing so, and her hand falls quickly to one of her heavy breasts."
    "Her fingers are squeezing and tugging almost desperately at her own erect nipple."
    "I see that she's trying to add yet more intensity to the act, hoping to bring about her climax as she does so."
    "Giving her one last yank on the leash, I feel myself letting go too."
    "I have no fear of thrusting forwards for a final time as I cum inside of her, sure in the knowledge that she's already pregnant."
    "Utterly exhausted, I expect to collapse at her side..."
    hide emma
    "And it's then that I suddenly wake up, bathed in sweat, wrapped in sheets and with the sensation of my own fast-cooling cum running down the inside of my thigh."
    $ renpy.end_replay()

label gal_hanna_masturbate:
    call gallery_anonymous50000_setup_hero

    call gal_setup_hanna

    $ game.room = "gym"

    scene bg black
    "There’s nothing like a nice shower after a good, sweaty workout."
    "The whole body gets reinvigorated, and I come out stepping clean and ready to tackle the rest of the day."
    "I let the water run for an extra long shower, enjoying not having to pay the water bill to feel the hot spray over my body."
    "Luckily, the gym is pretty dead this time of day, so I get the whole locker room all to myself with no one questioning me."
    "As I continue to appreciate my ‘me’ time, something makes me listen."
    "There’s a locker slam, and a shuffling of clothes. Heh, no problem."
    "Just a couple dudes in a locker room after exercising."
    "Nothing wrong with that."
    unknown_girl_say "A... ahh..."
    "W... what!?"
    "That sound—that’s no dude!"
    "There’s... a woman in here?"
    "I wrap the towel around my waist and poke my head out past the curtain."
    show hanna mast
    "I almost gasp when I see her—the woman from the treadmill!"
    "I’d recognize that tanned body and golden hair anywhere!"
    "But... she’s not wearing her gym outfit."
    "Is she... naked?"
    "Does she not know this is the men’s lockerroom?"
    "Shit... does she see me?"
    "What’s she doing?"
    unknown_girl_say "Aah... [mike.name],"
    "She lift up a piece of fabric, taking in a deep whiff and then shudders, letting out a long, sighing moan."
    "Oh fuck... that’s... that’s my underwear!"
    "She’s sniffing my boxers and... and that’s not all."
    "She lowers her one hand down along her body."
    "It still glistens with the sweat of her intense workout."
    "I can see everything, from her amazing abs and her well-toned arms, down to her legs, spread apart, her sex quivering in desire."
    "She pinches at her erect nipple, letting out a little gasp."
    "She holds my trousers in her other hand, and shuffles the fabric around until she gets right where my dick would be."
    show hanna mast b
    unknown_girl_say "Mmm fuck, that... that’s some good smell,"
    "She whispers to herself, but the echo-filled room allows me to hear all. "
    unknown_girl_say "But it doesn’t cover up your musk, [mike.name],"
    "A dreamy face fills her as she rolls her eyes back. "
    unknown_girl_say "Oh... yes..."
    "I take a few tentative steps out of the shower, tiptoeing my way to the bench, but hiding behind a series of lockers."
    "She lays on her belly, draping the underwear over her face as a blush passes over her flushed face."
    "It’s a whole pallete of intersting colors on those cheeks of hers, but she’s not done yet."
    "Her finger trails down lower on her body when she keeps talking. "
    unknown_girl_say "Y... yeah... I didn’t know how to tell you..."
    "Her fingers start rubbing over her lips. "
    unknown_girl_say "I’m a real fitness freak. I love everything.. Everything about it!"
    "She gasps as two fingers dip inside. "
    show hanna mast b wet
    unknown_girl_say "Ah, you like... you like that?"
    "She gives me no chance to answer. "
    "Does she even know I noticed her?"
    "No, obviously, she still thinks I’m in the shower. "
    "Is she... is she waiting for me to get out?"
    unknown_girl_say "Oooh... fuck me, [mike.name],"
    "Her fingers pushes deep inside of her. "
    "She rubs her clit with her palm and takes another long hit of my smell."
    unknown_girl_say "Th... that’s right! I love it. Your smell, your taste, aaanh!"
    "She lifts her ass upward, lifting up onto her toes as she cries out. "
    unknown_girl_say "Yeah, come on..., let’s do it! It’s the best exercise. Rougher, rougher!"
    unknown_girl_say "Burn those calories, build that muscle so you can pound me longer next time!"
    "She squirms, biting her lip. I can’t help myself but to keep watching."
    "Obviously, she thinks I’m some kind of fitness god."
    "With the rate she fingers herself, I start to get a little jealous with myself."
    "She throws my trousers to the side and gropes around the ground blindly as she handfucks herself."
    "I kneels down and grab my sweaty boxer shorts and toss them back closer to her."
    "Her groping fingers grip at the fabric and she brings it up to her face."
    unknown_girl_say "Oh, fuck yes..."
    "She hisses, and then just shoves the crotch right into her face. "
    unknown_girl_say "Ooooh, fuck! That musk!"
    "She laughs a little."
    unknown_girl_say "It’s the greatest smell. Come on, [mike.name], fuck me like the animals we are."
    unknown_girl_say "This... this is what our bodies are for!"
    show hanna mast wet squirt
    "She rocks her hips wildly in a rhythm with those fingers, her gasps getting louder and louder."
    hide hanna
    "I tiptoe my way back, keeping her thrusting movements in my eyesight, and soon, I get back to the shower stall."
    "With a loud slam, I turn off the water, leaving a few dripping droplets of water to fill the now quiet room."
    "From her location, she bites her finger, stifling back a few small whimpers. "
    "She then sits up quickly, shuffling into her clothes, wait... was she not wearing underwear before!?"
    "Before I could register that idea, she already closed the door, leaving me alone with the slam."
    "When I return to my bench, I whistle—the whole area doesn’t look like anyone had been there. "
    "All my clothes were back in my locker where I left them. "
    "The only thing different is the stain at the bench."
    "Here I thought this girl was out of my league. "
    "Now, it seems like I’m the one SHE looks up to."
    "..."
    "..."
    "But what the hell is her name? And how the hell do I introduce myself NOW!?"
    $ renpy.end_replay()

label gal_hanna_event_03:
    call gallery_anonymous50000_setup_hero

    call gal_setup_hanna

    $ game.room = "gym"
    scene bg gym

    show hanna
    "After a long work out, I can’t help but notice just how much Hanna looks at me as I wipe my brow."
    hanna.say "[mike.name]. There’s no one else around. We got the whole gym by ourselves. Do you want to get cleaned off?"
    mike.say "Heh, and here I thought you liked being dirty."
    "She smirks at that and turns around heading towards the women’s lockerroom."
    hanna.say "Alright, then, see you next time!"
    hide hanna
    "I shrug and make my way back to the locker room."
    "There, I undress and get into the shower."
    "Nothing quite like washing off after a great workout, that’s for sure!"
    "As the water washes over me, the curtain opens quickly, and standing there just on the other side is Hanna, biting her lip and dressed in her white gym gear still."
    show hanna
    hanna.say "Hey there, [mike.name], mind if I join?"
    "I step back and usher Hanna inside."
    "She slowly steps on in, pressing her body up against mine, water puddling up on her chest as she sighs out."
    hanna.say "I’ve been wanting to do this since our first rep."
    hide hanna
    show hanna bj outfit
    "Soon, she slides down along my body, painting my chest with her tanktop."
    "The water spills out between and over her breasts, the white outfit getting heavy and transparent as it sticks to her body."
    "Its almost as if she is wasn’t wearing anything, but much, much hotter!"
    "Her breasts run down over my cock."
    "It springs free from between her breasts, quite ready for the attention now."
    "As the water rolls down her face, she looks up to me with half-lidded, lustful eyes."
    "She leans in, breathing with heated breaths over my skin."
    show hanna bj outfit suck
    "The hunger in her eyes is real as she takes in my member."
    "She hums, groaning louder than the spray of water as she puts her hands off of my thighs and over her tits."
    "Her lips wraps around the head of my cock as she starts to bob up and down along my length, always looking up at me as she does it, seeking my approval, craving my satisfaction."
    "The wet fabric wraps around my flesh. Honestly, I can’t say I’ve ever felt something quite like it before."
    show hanna bj outfit
    "The softness of her breasts mix with the rough stickyness of her top."
    "I wince as it catches my skin a moment, but she laughs, pulling away from my length. "
    hanna.say "Haha... yeah, a stupid idea."
    show hanna bj
    "Blushing, she peels her shirt upward and above her head."
    "As any red-blooded man would do, I take the oppurtunity and slide my dick on in between her tits until it pops out from her cleavage."
    show hanna bj suck closed
    "Now basically wearing my cock, she wraps her lips around it again, never breaking her eye contact through that entire exchange."
    "How long she goes without blinking, even in the shower, is crazy."
    "Now that her nice big tits wrap around my dick, with no sticky shirt to mess with me, I get more bold, and thrust forward."
    "She groans at the sudden increase in force, but takes it like a champ, bobbing her head over and over in the repetitive motions that only a fitness nut could truly appreciate."
    "Like I’m some kind of weights, she keeps up her tit reps."
    "She does give her body quite the workout as her tongue lashes under the head and up along the sides."
    "But even if a great athelete paces, it becomes impossible to hold out forever, and just like the runner who used too much of his speed at the beginning of the race, I can’t keep it up myself."
    show hanna bj cumshot
    "Instead, I yank her back, shooting my load all over her face."
    show hanna bj cum
    "Hanna groans in a loud and lewd cry as my cum mixes with the water already raining down on her face."
    show hanna bj
    "Soon enough, it will all wash away, but not before she runs her hands up over her cheeks and shudders."
    hanna.say "Aaah, nothing like the signs of a good workout."
    hanna.say "The body perspires... the muscles ache, the eyes grow heavy, and the cock shoots its load."
    hanna.say "It’s wonderful, isn’t it? What the body can do?"
    "I chuckle at that and sigh, leaning back against the shower."
    mike.say "Yeah, it is. But come here. Looks like you need a shower now, yourself."
    "Hanna hops up, wrapping her arms around me and pressing her chest against my body."
    "She nuzzles against me a bit, letting the water hit over our flesh for a bit longer before finally pulling away."
    hanna.say "Alright, well, could you get my back, [mike.name]?"
    "I grab the soap, delighted to do so."
    $ renpy.end_replay()

label gal_hanna_fuck_date:
    call gallery_anonymous50000_setup_hero

    call gal_setup_hanna

    $ game.room = "bedroom1"

    scene bg bedroom1
    show hanna
    "We make it through the bedroom door, barely, before my hands find my way to her waist, pulling her, gently, in to me."
    "I’ve been dying to get my hands on her."
    "I run my palms down the curve of her waist, down to her hips, and Hanna gives a soft, coy giggle, and gently presses the door closed behind me with her fingertips."
    "Her body feels as nice as I’d imagine it would."
    "I feel her everywhere -- over her tight abs, the toned muscles of her back, her plump, firm ass, and finally, up to her soft, heavy tits."
    hide hanna
    show expression "hanna kiss "+hanna.get_clothes()
    "Our lips find each other’s, as if she can’t get enough of me feeling every inch of her hard work just as much as I can’t get enough of feeling the animalistic perfection of her."
    "Her fingertips press into my back, pulling me closer, and I allow her breasts to press against me as I relent and grip instead at her asscheeks, giving them an appreciative, squeezing massage as our tongues wrestle for dominance."
    "Somewhere in the midst of this heated, eager dance between our mouths and our hands, I manage to move her over to my bed, sometimes nearly lifting her by her ample rump as I dig my fingers into the flesh."
    "There’s just something about feeling the body of a woman who worked for it, who’s really committed herself to taking care of it."
    "It’s like exploring the taste of something made by a master chef; something not just anyone has the skill or discipline to create."
    "I need to taste it."
    "I need to have her, now."
    "She’s earned this body, and I’ve earned her."
    "I move her to the bed, and lean myself forward over her as it presses against the back of her knees, making them buckle and allowing me to fall on top of her, propping myself up by my knee just beside her hip."
    "Our kiss breaks apart, and she stares up at me, soft, heated panting escaping her lips. Her eyes fix on mine with adoration and lust, and I know she wants this as badly as I do."
    hide expression "hanna kiss "+hanna.get_clothes()
    show hanna blush
    "She still seems a little bit shy, almost, when I slide my hands back up her stomach and under her shirt, dipping my fingertip beneath the band of her sports bra and hungrily cupping the soft, full weight of her breast."
    "But if she has any reservations about this at all, she forgets them immediately as I brush the pad of my thumb over her nipple, eliciting a soft, mewling moan and a shudder out of her."
    "She arches her body to allow me to slide off her shirt and bra in one fluid motion, leaving her bare upper body behind there on my blankets like a greek sculpture."
    show hanna underwear blush
    "A finger makes its way up to her lips, and she closes her teeth gently over the tip of a fingernail, watching me with a slight, demure blush on her cheeks."
    "I don’t know what she has to be shy about."
    show hanna naked blush
    "She looks amazing. I feel an aching, hungry throb against my genes, and get back to work, tossing her shirt and bra aside and quickly removing the remainder of her clothing, ravenous to see her fully exposed for me."
    "It takes no time at all for me to follow suit, and within the minute I’m standing there before her, rock hard, watching her squirm timidly a little bit in my sheets as I take the sight of her in."
    mike.say "You want this?"
    "The blush on her cheeks is still present, but she nods, and allows her tongue to slip from between her teeth, licking sexily along the finger whose nail she’d been nervously clasping between them."
    "My cock gives another eager throb in return."
    mike.say "Good. Because so do I."
    $ CONDOM = ""
    if not hanna.is_visibly_pregnant:
        menu:
            "Use a condom":
                "One last thing."
                "I take a step back to where I’ve discarded my jeans and take the condom out of my pocket, slipping it on."
                $ CONDOM = " condom"
            "Do it raw":
                "I step forward to the bed, like a werewolf stepping up over a sheep, ready to devour her whole."
                "She looks ready and willing, but then seems to realize something, and draws a sharp, almost inaudible gasp."
                "Blushing madly she end up smiling at me and signing me to come closer."
    "I crawl myself back up and over her, where I had been when we’d been kissing here moments before."
    "She seems to hesitate, again, though I know by the look deep in her eyes that she wants it, and I expect fully to take control of this from beginning to end, which is fine by me."
    "But she stops me, just as I’m about to dip down and slip it in, pressing one of her hands to the center of my chest."
    hanna.say "Actually…"
    "What now?"
    "She lowers her lashes a moment, meekly, turns her face slightly, then looks back up and locks her eyes on mine with a new confidence."
    hanna.say "I want to be on top."
    "Oh."
    "I’m absolutely not about to protest."
    "I shift myself off of her and lay down on the bed while she gets up onto her knees, laying myself back onto my pillow and making myself comfortable."
    "I’m still standing at full attention for her."
    "She reaches forward and takes my cock in her gentle grip for a moment, and it gives another twitch in response."
    "There’s a spark in her eye, suddenly, and she crawls up and over me, holding my erection steady beneath her as she positions herself over me, and carefully, tantalizingly, lowers herself down."
    show hanna cowgirl up
    "I let a low moan roll over in my chest as she takes me in, steadily, like a champ."
    "She’s hot and tight there, too, just like the rest of her body."
    "It seems to squeeze me in and massage me as she takes me to the hilt, and I let my eyes roll closed for a moment and tilt my head back into the pillows."
    show hanna cowgirl down
    "She starts to move, cautiously at first, milking every inch of my cock in her tight, silken grip."
    "It’s bliss. I reopen my eyes to watch her, admiring every motion of her toned body."
    "The look on her face is nothing short of determined, now, almost animalistic. Her breaths are coming heavy already, and I know it’s not from fatigue."
    "There’s a hot red flush to her face as she works, leaning her body back and allowing me to see its full glory, rolling and tight like an animal as she grinds my cock in and out of her slick folds."
    "At first the motions are controlled, but then her hips start bucking, and her heavy breathing devolves into needy, desperate moans."
    show hanna cowgirl bounce
    "I feel like I could bust already, just watching her, the muscles rippling as she moves, the growing need and frantic lust that’s painting itself across her face as I fill her to the hilt with every grinding motion."
    show hanna cowgirl normal speed
    "After a few minutes of this she seems to not be able to take it anymore, and leans herself forward, gripping me for leverage as she shifts her feet back beneath her and starts to bounce violently onto my shaft, her moans getting heavier and deeper as she drops the weight of her body onto it."
    show hanna cowgirl bounce speed pleasure
    "She seems to have changed completely from the shy, blushing girl from minutes ago."
    "Her motions get more and more aggressive, until she’s slamming her soft pussy lips down onto me as hard as she can, her tits bouncing beautifully, like she just can’t get enough."
    "I decide to help her with that."
    show hanna cowgirl bounce speed pleasure sweat
    "Bracing myself by grabbing onto her, I thrust up to meet her, and her moans become near-screams."
    "She doesn’t speak."
    "She doesn’t seem to remember how to, fully focused on this, absorbed in the pleasure, losing her mind while we slam against each other, just the wet, smacking sound of two hardened bodies meeting with an animal drive."
    "She starts to squeeze, rhythmically, around me, and I know she’s just about done."
    "I speed up my thrusts into her, and her eyes roll back into her head as she starts to quiver on top of me, what seems like the only word she still remembers escaping her lips in a whimpering moan."
    show hanna cowgirl bounce speed ahegao
    hanna.say "Mmmmmh..."
    "A gutteral, almost growling moan escapes her as she digs her fingers into me, deep, spasming around me as I thrust into her like a jackhammer, pumping until I find my own release deep in her quivering walls."
    show hanna cowgirl bounce speed ahegao cum
    "I’m spent, almost as soon as my balls are."
    hide hanna
    "It takes me a few minutes to even regain my senses and realize that I’ve closed my eyes, just trying to catch my breath."
    "Hanna has collapsed beside me, at some point, her own chest and beautiful breasts still heaving from the encounter."
    "She breaths a musical, satisfied sigh, and rolls herself over, curling up against my side."
    "Her arm across my ribs and hand resting just above my collarbone are warm and soothing in our post-intimacy bliss, and I let my eyes fall back closed, shifting an arm around her to pull her in closer."
    "The both of us are asleep before we can even consider cleaning up."
    $ renpy.end_replay()

label gal_bree_sasha_threesome:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bedroom1"
    scene bg bedroom1
    "It still feels bizarre to me to have come to the point where I'm living with two very different, but equally desirable women."
    "Even more so that my luck has turned around to the degree that not one, but both of them are also involved in a sexual relationship with me."
    show bree naked blush at left
    show sasha naked blush at right
    "A part of me can't keep from glancing from Bree to Sasha and back as they recline, naked on the bed waiting for me to join them."
    "Seeing me hesitate, they chuckle wickedly and shoot each other a conspiratorial look."
    bree.say "What are you waiting for?"
    sasha.say "Yeah - I promise we will bite!"
    "I climb onto the bed between them, still not sure where to look thanks to the appealing nature of each girl waiting for me."
    "Before I can decide where to start, Bree and Sasha rise to their knees."
    "Bree comes at me from the left and Sasha from the right, leaning in to kiss me at the corners of my mouth."
    "Neither of them kisses me full on the lips, but instead they tease me with their tongues and then begin to move downwards."
    "At the same time, I can feel their breasts brushing against my chest, and I reach out to take one from each girl in my hands."
    "Pinching and squeezing at their nipples, I enjoy the subtle differences in feel between the two breasts as I massage them."
    "Bree moans in appreciation as I twist her nipple between my fingers, and Sasha gives a delighted growl."
    "For a moment, the three of us are held there, just enjoying the sensations of each other."
    "But I can feel myself getting stiff and the heat from the girls is almost palpable in the air."
    "There's no way that this is going to be just a matter of kisses and the fondling of breasts, and everyone knows as much."
    "Suddenly there are hands, lips and bodies everywhere."
    "No one seems to be taking control, so I decide to push for what I want right there and then."
    menu:
        "Sasha eat Bree out":
            "As if Sasha and I are communicating on a psychic level, I press Bree's shoulders down while she does the same with her legs."
            "Bree doesn't resist, her eyes instead focused on my dick as it now hovers over her face."
            hide sasha
            hide bree
            show bree pool oral bedroom naked
            "I take hold of her head and gently guide her mouth as she takes the tip inside."
            show bree pool oral bedroom open sasha naked
            "Just as I start to feel the unbelievable sensation of her tongue snaking around the head, Sasha leans herself towards Bree's lower lips."
            "I watch as the other girl begins to tease and tickle Bree with her tongue, expertly probing and licking, more with each passing second."
            show bree pool oral bedroom open sasha squirt naked
            "Unable to see what is being done to her, I feel Bree's body shudder from the pleasure, making her attentions to me all the more intense and unpredictable."
            "I feel guilty to admit it, but part of me feels as though it's Sasha using her mouth on me, like we've turned Bree into nothing more than a human toy for our own pleasure."
            show bree pool oral bedroom open sasha cum naked
            "Shamefully turned on by the mere thought, I can't keep myself from cumming sooner than I wanted."
        "Sasha use a strap-on on Bree":
            hide bree
            hide sasha
            show bree doggy sasha
            "I guide Bree down onto all fours and she doesn't resist me, her eyes instead fixated on my cock as it hangs before her face."
            "Before she can reach out for it with either her hands or lips, Sasha comes up behind her, taking hold of her arms."
            "Bree's cheeks redden at the sudden realisation she's being forced into a submissive role, but we press on regardless of her reaction."
            show bree doggy suck
            "As Sasha forces her forwards and she accepts my dick into her open mouth, it's only then that I see the other girl has hastily strapped something around her own waist and groin."
            show bree doggy suck sasha scream
            "Sasha grins wickedly at me over Bree's back as she lowers the impressively-sized strap-on she's wearing and pushes from the opposite direction."
            "Bree's shocked whimperings of surprise translate into an unpredictable and yet exciting sensation for me, as she moans around my dick."
            "Sasha enthusiastically makes use of the strap-on, thrusting away inside of Bree until she's covered in a sheen of sweat from the effort."
            show bree doggy suck sasha ahegao
            "We lock eyes, both majorly aroused by the way in which we're using Bree as a vessel for our own pleasure."
            show bree doggy deep pull sasha ahegao
            "I use the last of my energy to thrust myself still further into Bree's throat, so that she had no choice but to accept it."
            show bree doggy deep pull cuminmouth sasha ahegao
            "Moments later, I feel myself losing it and releasing all that I have in one go."
    hide bree
    "Nobody speaks as we lie in a slick pile of bodies and limbs, cooling rapidly but still feeling the aftershocks."
    "They say that people only complain if they're unhappy with the service."
    "So I'm happy to read the silence in the bedroom as quiet satisfaction on the part of Bree and Sasha."
    "I know for sure that I have no reason whatsoever to complain."
    $ renpy.end_replay()

label gal_breeSasha_shower_ffm:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bathroom"
    scene bg bathroom

    menu:
        "Start scene with..."
        "Bree":
            show bree naked
            "I pull the shower-curtain aside and step in behind her, the first thing Bree knows about it is the sensation of my cock against her backside."
            "She lets out a yelp of surprise, throwing her arms up and allowing me to step forwards and wrap my arms around her."
            mike.say "Surprise, Bree!"
            bree.say "Oh, [mike.name] - you scared the life out of me!"
            "She's leaning back into me by now, letting me take a little of her weight."
            mike.say "I'm sorry, Bree...would you like me to get out of your hair?"
            "I run my hands over her thighs as I say this, letting her feel my dick up against her buttocks."
            "She lets out a chuckle, and I feel her reach around to stroke my cock."
            bree.say "No...you're here now, so you might as well stay and let me help you get cleaned up!"
            show sasha at left
            show bree at right
            sasha.say "Can I join in?"
            mike.say "That would be great."
        "Sasha":
            show sasha naked blush
            "She's already standing under the cascading water by the time I'm finally naked, and I watch it run in rivulets over her body."
            "Sasha's hair quickly becomes a mane of soaked tendrils that surround her pale features."
            "The water trickles over her milk-white skin, making her breasts and slender legs all the more alluring to the eye."
            "I take a deep breath and step into the shower, feeling the water begin to rain down on me too."
            show sasha at left
            show bree at right
            bree.say "Can I join in?"
            mike.say "That would be great."
    scene bg bathroom
    show bree at left
    show sasha at right
    if bree.is_collared and sasha.is_collared and bree.sub >= 50:
        mike.say "The shower's ready for us all to hop in there together."
        mike.say "But first I'm going to need the pair of you to strip off my clothes."
        mike.say "So get to it and be sure to fold them neatly as well."
        "Without so much as a question or complaint, Bree and Sasha set to their task."
        "Together they strip me from top to bottom, folding each and every piece of clothing they remove."
        "But while they remain silent throughout, I can see them eyeing up what they reveal."
        "And when they come to removing my pants and underwear, their interest becomes all the more intense."
        "Neither of them falls to the temptation to touch my cock, yet I can tell that they both want to."
        "And it's the knowledge of just how much they're having to hold back that begins to get me hard."
        "Of course this also means that their eyes are drawn back to it all the more."
        "Which, in turn, makes me that much harder."
        mike.say "Okay, into the shower you go."
        mike.say "And I want you to show me that you can share!"
    else:
        sasha.say "Doesn't he look nervous, Bree?"
        bree.say "Yeah, like a deer in the headlights!"
        "They saunter over to where I'm standing, smiling in a way that I should find a massive turn-on."
        "But instead I feel instantly paranoid and like I'm being sized up by a pair of hungry she-wolves."
        bree.say "You know, it is hot in here - maybe he's feeling it?"
        sasha.say "I remember what they told me in first aid class about heatstroke."
        sasha.say "You gotta remove a layer of clothing to cool the victim down."
        bree.say "Hmm...I think we should take off all of his clothes, just to be sure!"
        "Together they begin to strip off my clothes, brooking no objections and putting a finger to my lips whenever I try to speak up."
        "Pretty soon I'm naked too, and the girls stand back to admire their handiwork."
        bree.say "That's better...but he still looks nervous, the poor lamb!"
        sasha.say "We could try to breathe some life back into him?"
        "Bree shakes her head."
        bree.say "No - I say we BLOW some life back into him instead!"
        "With that, they each grab one of my hands and pull me into the steaming shower."
    show shower 2bj bree sasha
    "Once we're all standing in the shower together, Bree and Sasha sink to their knees before me without needing any encouragement."
    "They work so well as a team that I can't help but wonder if they've taken the time to plan all of this out beforehand."
    "Bree takes the lead, beginning to stroke the shaft of my cock with one hand and teasing the tip with her tongue."
    "While Sasha cups my balls and starts to lick them slowly, sucking one into her mouth at a time."
    show shower 2bj breemouth
    "Bree looks up at me as she finally takes my cock into her mouth, holding my eye the whole while."
    "It's like she wants me to see the effect that it's having on her at the same moment that I feel the sensations myself."
    "Just as I think Bree can't swallow me any further and that she must be about to choke, she slides my cock out of her mouth again."
    "Only her lips linger on the very tip, and I'm clueless as to what she's doing until Sasha's lips appear on the other side."
    "As smoothly as it's possible to imagine, Bree surrenders my cock to Sasha's intentions, while she takes over caressing my balls."
    show shower 2bj sashamouth
    "But where Bree was attentive and fairly meek, Sasha instantly sets a different tone."
    "She smiles impishly as she uses her teeth almost as much as her lips and tongue."
    "When she takes me into her own mouth, it's like being pleasured by a predatory animal."
    "And where Bree stroked my shaft, I can already feel Sasha's nails, sharp and sensual against my tautly stretched skin."
    "If asked to choose, I couldn't honestly say that I could pick Bree's warm gentleness over Sasha's exquisite pain."
    "But what I do know is that if this keeps up for much longer, I'm going to cum!"
    if bree.is_collared and sasha.is_collared and bree.sub >= 50:
        "As nice as the attention that I'm getting from the mouths of my bitches might be, I want to shoot my load into a more intimate hole."
        "A short tug on each of their leads lets Sasha and Bree know that I've had enough of what they're doing and that it's time for a change."
        "But as we're building up towards a peak and not about to slacken off any time soon, they don't need to be told what it is that I want next."
        "Both of them kneel before me, looking up with smiles on their faces and appeals to be picked in their eyes."
        "On a whim, I give Sasha's lead a second tug, and watch as she happily gets to her feet in anticipation of what's to come next."
        "Bree looks disappointed, but she's well-trained enough to know that she shouldn't complain."
        "As soon as I have Sasha's buttocks within easy reach, it's time to begin."
    else:
        mike.say "Ah...ah...I'm gonna..."
        "Bree and Sasha don't even need me to finish the sentence to know what's up."
        "They exchange knowing glances, even as Sasha lets my cock slip out of her mouth."
        "Still kneeling in the bottom of the shower cubicle, they begin to play what looks like a game of Rock, Paper, Scissors."
        "Bree goes first, revealing scisors, but a split second later, Sasha has rock."
        "Showing good grace even when losing, Bree shrugs and backs off a little, letting Sasha claim her prize."
        "I have no idea of just what that could be, until she rises to her feet and turns her back on me."
        "Sasha glances over her shoulder, giving me an inviting smile and shaking her buttocks just enough so that the message can't be misinterpreted."
    show shower ffm
    "The combination of the warm water showering down on all three of us and the games that we've already been playing mean that Sasha is enticingly soft and compliant."
    "I take a firm hold of her buttocks, enjoying the sensation of just how slippery they feel as the water cascades over them."
    "Sasha makes no protest whatsoever as I part them and then pull her smoothly back and onto me in one movement."
    "But if her skin is soft and yielding, then the inside of her pussy is suddenly tight and willing to put up more of a fight."
    "I begin to thrust into Sasha with ever more enthusiasm, feeling her quiver and shake in response to my efforts."
    "Looking up, I see that Bree is leant against the tiled wall of the shower, her arms crossed as she watches us."
    "She's trying to look resigned to the way things have played out, but it still feels wrong for her to be just watching."
    "Soon, though I'm vigorously pounding away on Sasha, I'm getting off as much on watching her and Bree as anything else."
    "Her hands are playing all over her body in response to Sasha's attentions."
    "Stroking her thighs and squeezing her breasts to exorcise some of the feelings overtaking her senses."
    "When Bree's own hands reach down for her pussy too, probing the folds and creases that Sasha neglects as she probes deeper, I feel like I can't go on much longer."
    "Even as Bree begins to stroke herself towards an orgasm, I'm losing myself inside of Sasha."
    "Afterwards, all three of us stand beneath the still falling water, letting it wash away the sweat and other things that have accumulated."
    "All that can be heard over the pounding of the droplets is the sound of our own breath as it comes in ragged gasps."
    $ renpy.end_replay()

label gal_bree_sasha_threesome_2:
    call gallery_anonymous50000_setup_hero

    call gal_setup_bree

    $ game.room = "bedroom1"
    scene bg bedroom1
    show bree naked at left
    show sasha naked at right
    "As much as there's the excitement and thrill of living out a threesome, there's also always a faint feeling of unspoken tension hanging over it all too."
    "How could there not be, especially when the genders of the people involved means that you have two of one thing and one of the other to go around?"
    "No one ever talks about it beforehand, probably wouldn't even if they had the chance for fear of looking like they were trying to steal the lion's share for themselves."
    "But I can always feel the slight sense of competition between Bree and Sasha before we get up to something as a trio."
    "Neither of them would admit it, but they're both wondering just who's going to be the one to get to ride my dick."
    "For my part, I know that I should probably make sure that harmony is achieved and that nobody ends up feeling left out."
    "But I'm only human - how can I pretend that knowing two such hot girls are basically trying to outdo each other for that same reason?"
    "I feel like that right now, with the door to my room firmly closed behind us and the girls stripping off in front of me."
    "As I take off my own clothes, I can't help feeling like some kind of prize stallion that's having broody mares paraded in front of him."
    "Each one of them is enough to make me desperate on their own, but together it's going to be almost impossible to choose between them."
    "In the end, I'm, just going to have to come down and make a choice, for better or worse."
    "It's just then that I catch the twinkle in Sasha's eye."
    "Maybe it's nothing more than my imagination, desperately looking for an excuse to pick one over the other."
    "But there seems to be something darker and more sultry in Sasha's gaze - spice as opposed to Bree's own delightful sweetness."
    "Whether I'm right or wrong, I'll go with that."
    "If I wait and ponder it any longer, I'm afraid that the moment will pass and the mood die completely."
    if sasha.is_visibly_pregnant:
        "Sure, Sasha didn't have much trouble turning me on before she fell pregnant - after all, one kind of followed on from the other!"
        "But there's just something about the sight of her with that big, round belly that makes me want to do it all over again."
        "As I take her by the hand and make it plain that I want her in front of me, back to belly, she sways like a beautifully ripe fruit."
        "Once she's standing in front of me, I feel as though I'm about to have sex with a primeval fertility icon brought magically to life."
    elif sasha.get_flag_value("boobjob"):
        "Don't get me wrong, I love the natural size and shape of Bree's breasts."
        "But there's just something so wonderfully fake and dirty about the implants that pump Sasha's up to a comparable size."
        "As I take her by the hand and make it plain that I want her in front of me, back to belly, they bounce and sway like rubber balls."
        "Even when she's got her back to me, I can still see them sticking out in front of her!"
    elif sasha.get_flag_value("haircut"):
        "I reach out and take hold of Sasha's hand, leading her to stand before me and then turn her back."
        "Her ass is mere inches away from my already rising cock, and I can see the black roots of her blonde hair up close."
        "I don't know exactly why, but the sight of where the black meets the blonde always gets me worked up."
        "Maybe it's because it makes her look so delightfully trashy and cheap..."
    elif bree.is_collared and sasha.is_collared:
        "Bree and Sasha are obediently standing before me in their collars, a fact that should make the whole thing that much easier."
        "But still it feels a hard decision to make as I take hold of Sasha's lead and make it plain that she's the one I'm set on actually fucking tonight."
        "While she looks instantly delighted to have been chosen, I can see Bree trying to hide her disappointment so as not to be guilty of spoiling the moment."
        "Maybe that's what inspires me to be a little more forceful than I might otherwise have been as I tug Sasha's lead to have her trot around in front of me."
    "Eager to begin, Sasha clambers hastily onto the bed before me, looking back over her shoulder to be sure that I'm following."
    "She need not have worried in the slightest, as her thighs moving in this way means that I'm treated to an intimate view of what lies between them."
    "Even though we've hardly begun, I can see that her lips are becoming ever more slick in anticipation."
    "In fact, I swear that I can almost hear them make a liquid sound as she moves."
    "And right now, there's nowhere that I want to be more than right spot right there."
    "In all, Sasha can't be more than a couple of feet onto the bed before I'm up and after her."
    hide bree
    hide sasha
    show breeSasha threesome out
    "I catch her none to gently around the waist, taking her in a firm grip that makes it clear I don't intend for her to go any further."
    "She yelps in genuine surprise at the feel of me grasping her and taking full control of the proceedings."
    "But I also not with the faint beginnings of a smile that she offers no protests and makes no effort to break my hold upon her."
    "Keeping my hands in the same position as they were when I grabbed her a moment before, I now pull Sasha back towards me."
    "At the same time I thrust myself forwards to meet her, trusting to the design of nature to ensure that my aim is true."
    "For a second to two I think that my cock is going to go straight up her ass."
    show breeSasha threesome pussy
    "But then I feel the slick sensation of her pussy, and it spurs me to push on even more hastily than before."
    "I don't enter Sasha in the most gentle or smooth of motions, but this isn't an occasion for subtle entrances."
    "Even though she's already more than a little wet in anticipation, I still need to keep up the pressure and push hard to make it in one go."
    "As I show no signs of mercy to Sasha, I comfort myself with the clear evidence that she's liking this kind of treatment."
    "All the while she's gasping and moaning in what can only be a rough and breathtaking kind of pleasure."
    "And there's going to be plenty more of that kind of treatment to come, as the rough push to get inside of her has made me hungry for more of the same."
    "With every single thrust that I make into her, I feel like I'm trying to fill Sasha's pussy and get as deep in as possible."
    "Each movement of mine seems to shake her to the core, sending quivers and spasms through her muscles."
    "By now her moans have begun to turn into cries, and she's making them completely in time with my thrusts in and out of her."
    "I've been so distracted by Sasha, that when I feel someone leaning in close to, stroking my belly with their hands, I almost flinch in surprise."
    "Luckily for me, Bree sees the funny side of this, and begins to chuckle gently as she continues to caress me in the hope of getting some attention for herself."
    "I instantly feel bad for having almost forgotten that she was even in the room with us, let alone supposed to be a partner in our love-making."
    show breeSasha threesome bree
    "Unable and more than a little unwilling to be distracted from what I'm doing with Sasha, I let go of her waist with one hand and reach out towards Bree."
    "Guided more by instinct than anything else, I feel for the space between her thighs."
    "Luckily for me, I find my hand gripped firmly and pulled straight towards what had been my ultimate goal."
    "All I can say is that she must have been getting pretty excited from simply watching Sasha and I go at it."
    "Bree's crotch is wet and warm to the touch, and she wastes no time in pressing my fingers against her lips with almost desperate force."
    "Before it feels like any amount of time has passed, my fingers are finding their way ever deeper into her pussy."
    "Unable to fully divide my attention between the two tasks, I find myself pushing into Sasha and rubbing away at Bree with one single rhythm."
    "I can't honestly tell if Sasha senses a change in that same rhythm as I'm forced to accommodate Bree's needs, or else hears the other girls own sounds of pleasure."
    show breeSasha threesome out
    "Either way, she shifts beneath me and I can't keep my cock from slipping out of her pussy as she does so."
    "At first I can only think that she must be annoyed at losing the largest share of my attention."
    show breeSasha cumshot suck
    "But then she surprises me, and probably Bree too, by pushing her down onto the bed and leaning over her to snatch my cock into her own mouth."
    "The sudden change from being the one making the effort to please two other people to having one of them pleasuring me alone is sharp and sudden."
    "It's all that I can do to keep from losing it the moment that Sasha's lips close around the head of my dick."
    "She must sense that this means I'm about to cum, as she quickly releases me and waits poised for the climax."
    "But even so, there's no way to tell just what she intends to do when it finally arrives."
    menu:
        "Cum on Bree":
            "Much to my surprise, and again to Bree's too, Sasha backs off just enough to let me cum all over the other girl's chest."
            "Bree yelps and laughs in genuine surprise as the warm cum spurts and sprays onto her naked breasts."
            show breeSasha cumshot lick cum
            "But even before I've finished losing myself over the prostrate female form before me, Sasha leans back in again."
            "This time she has her tongue out and ready, wasting no time in licking away at the lines of sticky, white fluid running down Bree's breasts."
            "Each and every mouthful that she laps up is a sensual experience for the both of them, as Sasha is sure to pay close attention to not missing a single drop."
            "She chases the cum around Bree's nipples, between both breasts and finally down her stomach, swallowing each mouthful with relish."
        "Cum on Sasha":
            show breeSasha cumshot suck cum
            "Sasha surprises us both with her skill, if not as to her intentions, when she somehow manages to catch most of the cum in her mouth."
            "Only the smallest amount either misses her lips to spatter onto Bree's chest below, or else dribbles down Sasha's chin."
            "But then she looks down at the other girl with a mischievous smile on her face, lowering her head until they're mere inches apart."
            "Bree opens her mouth, meaning to ask what Sasha's up to, and that's all the opportunity that she needs for what comes next."
            show breeSasha cumshot spit cum
            "Quick as a flash, Sasha spits the mouthful of cum between Bree's open lips, making her eyes bulge wide with shock."
            "It's all that Bree can do to cough and splutter the second-hand cum down before it hits the back of her throat and chokes her."
    hide breeSasha
    "Though I'm exhausted and drenched in sweat by the time the whole thing is over, I still feel that I can't be nearly as spent as either Bree or Sasha."
    "Both are sprawled on the bed before me, bathed not only in their own perspiration, but a good amount of my own cum as well."
    "I don't bother to offer any invitations or suggest that they stay to sleep in my room if they like, as I'm frankly too tired to care."
    "All I want to do is find a portion of the bedclothes that we haven't completely soaked between the three of us and collapse."
    "Finding both or either of them by my side when I finally wake up would be a plus, but I'm not about to let the thought of it's likelihood keep me awake even a second longer."
    $ renpy.end_replay()
