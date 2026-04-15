#No more waifus must suffer under the tyranny of ugly ba$t4rds.#
label reona_event_04_dump:
    scene bg pub
    "The past few days have been pretty much all go for me."
    "College and work seem to have both gone crazy at the same time."
    "And so the first chance I get, I head down to the pub for a break."
    "I'm not meeting anyone else down there or hoping to bump into anyone either."
    "All I want is a genuinely quiet couple of drinks in the Winchester."
    "And I'm pleasantly surprised to find that's exactly what I get."
    "Sure, I say hi to the bartender and a couple of other familiar faces."
    "But everyone seems to get the message when I find a quiet corner."
    "And then they just leave me alone to enjoy my drink and my own company."
    "Finally I can feel myself starting to relax.\nMy muscles are beginning to unwind too.\nIn fact, I feel like I'm letting everything go."
    show reona angry
    "Policeman" "{color=#FF0000}♥♥♥♥♥♥♥♥♥♥NTR WARNING !!♥♥♥♥♥♥♥♥♥\n{color=#000000}If you rush to the bathroom you will see unwholesome sexual activity.\n{color=#FF0000}♥♥♥♥♥♥♥♥♥♥Are you ready?♥♥♥♥♥♥♥♥♥♥"
    $ result = renpy.display_menu([("Are you ready to see unwholesome sexual activity?  Yes", 1), ("No, In fact, I prefer to pretend nothing is happening.", 2)])
    if result == 2:
        $ reona.flags.confronted_cheat = True
        return
    "No...wait...\nThat's my bladder I can feel wanting to let go!"
    "Leaping up from my seat, I hurry over to the bathroom."
    "And I only just make it to the urinals before it's too late."
    scene bg publicbathroom with fade
    "As I empty my bladder, I can't help letting out a sigh of relief."
    mike.say "Aah..."
    "???" "♥ Aaah... ♥"
    mike.say "Mmm..."
    "???" "♥ Mmmm... ♥"
    "Wait a minute..."
    "Since when was there an echo in here?"
    "I'm finishing up and putting things back into my pants by now."
    "So I can pay more attention to the sounds I'm hearing."
    "It doesn't take long for me to realise they're coming from one of the cubicles."
    "And then I see the walls shaking, like someone's pounding away at them."
    "My eyes move downwards until I see two pairs of feet under the door."
    "So it's a very specific kind of pounding going on in there!"
    "Well, one thing I do know is that it's none of my business."
    "I'm not about to hang around in here when someone's getting lucky in a cubicle."
    "And I'm not going to tell anyone about it, because I'm not a killjoy either!"
    "Instead I hurry out of the bathroom, trying not to make too much noise."
    scene bg pub with fade
    "But all that being said, I turn around once I'm back in my seat."
    "And I make sure to keep an eye on the bathroom door too."
    "Hey, I may not be a killjoy, but I am a human being!"
    "Of course I want to see who was fucking in there just now."
    "A few minutes later, I get what I wished for."
    show ryan casual at blacker, left4 with easeinleft
    "The door opens and a guy walks out of the bathroom."
    "And I have to say that he's a bit of a disappointment."
    "Because he's nothing special, just a guy you'd walk past in the street."
    hide ryan with easeoutright
    "So forget about him, because the girl he was with might be much hotter."
    "Hell, he could have been with a guy that was much hotter than him."
    "Who am I to judge?"
    "But when I finally see the girl, my jaw almost hits the floor."
    show reona casual flirt leftback at left with easeinleft
    "For a moment I think I must be mistaken."
    "That it must just be someone that looks like her from a distance."
    "But it's not, and I'm clutching at straws - because that's Reona!"
    show reona surprised leftnormal
    "And as if on cue, just to make it obvious what I'm seeing, she puts a hand to her mouth."
    "Because she just realised that she still has a line of cum on her lips!"
    menu:
        "Confront her":
            show reona normal
            "My head's telling me to stay right where I am."
            "That it's a bad idea to walk straight over there."
            "An even worse one to just confront Reona in the middle of the pub."
            "But all the same, I feel myself rising from my seat."
            "And before I know it, I'm striding towards Reona."
            show reona leftback at center with ease
            "I catch her as she's just about to walk out of the door."
            "So I make a point of putting myself between her and the exit."
            show reona surprised rightopen at center, zoomAt(1.5,(640,1040)), vshake
            "She jumps at the sight of me, clearly surprised by my sudden appearance."
            reona.say "Wha..."
            show reona happy
            reona.say "Oh..."
            show reona rightnormal
            reona.say "[hero.name], I didn't know you were in here too!"
            mike.say "I could say the same thing about you, Reona."
            mike.say "That was until I walked into the bathroom just now!"
            show reona normal
            show fx question
            "Reona looks confused for a moment."
            hide fx
            show reona embarrassed
            show fx exclamation
            "But then reality dawns on her, and I expect her to look guilty."
            "Or at the very least to look pissed that I caught her with another guy."
            "Instead she gives me a knowing smile and shakes her head."
            hide fx
            show reona normal
            reona.say "Oh no!"
            reona.say "We weren't that noisy, were we?"
            "Now it's my turn to shake my head."
            mike.say "What difference does that make, Reona?!?"
            mike.say "Quiet as a mouse or loud enough to raise the fucking dead."
            mike.say "I still just caught you having sex with another guy!"
            mike.say "What are you doing sleeping around behind my back?"
            show reona annoyed
            $ reona.love -= 10
            "Reona looks at me like I'm speaking a foreign language."
            show reona happy at center, zoomAt(1.5,(640,1040)), vshake
            "Then she lets out a burst of laughter."
            show reona devious
            reona.say "Are you for real?"
            reona.say "You don't own me, [hero.name]."
            show reona normal
            $ reona.sub -= 5
            reona.say "And you can't tell me what to do."
            "I'm about to fire back at Reona, to lay it on the line."
            show reona annoyed rightopen
            "But she holds up a hand to my face and then slips past me out of the door."
            hide reona with easeoutright
            "The gesture catches to totally unprepared, all but frozen with shock."
            "And by the time I snap out of it, Reona is long gone."
            $ reona.flags.confronted_cheat = True
        "Avoid her":
            show reona normal
            "I actually start to get up from my seat, to take a step towards Reona."
            "But then something makes me stop, makes me sit back down and look away."
            "I don't know if it's the embarrassment at knowing she's going behind my back."
            "Or maybe it has more to do with the fear of making a scene in my local."
            hide reona with dissolve
            "Whatever the reason, I make sure not to look up or in her direction."
            "In fact I keep my head down until I hear the sound of the someone walking out the door."
            "And when I take a gamble, looking up again, Reona and the guy are nowhere to be seen."
            "Safe in the knowledge they're gone, I find myself leaning back in my seat."
            "A sigh of what feels like relief escapes me, as though I just dodged a bullet."
            "But I still have no idea what to make of it all."
            "Or how I should react the next time I see Reona."
    return

label reona_event_04b_dump:
    if reona.love.max < 100:
        $ reona.love.max = 100
    hide reona
    show reona shy rightopen at center, zoomAt(1.5,(640,1040))
    reona.say "[hero.name]..."
    reona.say "There's something I have to ask you..."
    show reona angry
    "Policeman" "{color=#FF0000}♥♥♥♥♥♥♥♥♥♥NTR WARNING !!♥♥♥♥♥♥♥♥♥\n{color=#000000}If you rush to the bathroom you will see unwholesome sexual activity.\n{color=#FF0000}♥♥♥♥♥♥♥♥♥♥Are you ready?♥♥♥♥♥♥♥♥♥♥"
    $ result = renpy.display_menu([("Are you ready to see unwholesome sexual activity?  Yes", 1), ("No, In fact, I prefer to pretend nothing is happening.", 2)])
    if result == 2:
        return
    "As soon as I hear those words, it feels like my guts are dropping out of my ass."
    "Seriously, my stomach starts churning and I feel like I'm going to pass out, vomit or both!"
    "Because no guy in his right mind wants to hear a girl tell him something like that."
    "But all the same, I do the best I can to pretend that I'm not worried."
    mike.say "Oh?"
    mike.say "What would that be, Reona?"
    show reona leftback
    reona.say "Don't freak out, okay..."
    reona.say "But I wanna know if you're fucking any other girls right now?"
    "Oh no, it's every bit as bad as I thought it was going to be!"
    "I can't help glancing around, like I don't want anyone else to hear us."
    "And I swear that I can already feel myself starting to sweat too."
    mike.say "Wha..."
    mike.say "What's that, Reona?"
    mike.say "Me...sleeping with other girls?"
    "Reona shakes her head at my reaction."
    show reona happy rightnormal
    reona.say "Hey, I told you not to freak out!"
    reona.say "It's a perfectly simple question."
    show reona normal leftnormal
    reona.say "Are you fucking anyone else besides me?"
    "I always knew that Reona was a pretty forward kind of girl."
    "But I never thought she was this bold."
    reona.say "And if not..."
    show reona devious
    reona.say "Then why not?!?"
    "I'm already opening my mouth to say something the way of an answer."
    "Because I figure that I have to offer one, no matter how bad it sounds."
    "But I find myself stopping in my tracks as her words actually sink in."
    mike.say "Wait a minute, Reona..."
    mike.say "Did you..."
    mike.say "Did you just say 'why not'?"
    show reona happy
    reona.say "Of course I did!"
    reona.say "Why?"
    show reona normal
    reona.say "Did you think I was some kind of prude?"
    "I'm still struggling to get my head around what Reona just said."
    "And the implications of it are still eluding me even now."
    mike.say "But I..."
    mike.say "Normally girls are mad when I..."
    mike.say "When I even look at another girl!"
    "Reona makes a scoffing sound and waves away my concerns."
    show reona happy righthold leftback
    reona.say "Pfft..."
    reona.say "What the fuck do they know?"
    reona.say "Nobody died and made them queen of the world!"
    mike.say "So you'd be okay with me doing something like that?"
    mike.say "I mean, in theory...if the chance came up..."
    mike.say "To like...be with another girl?"
    show reona devious rightnormal
    reona.say "Hell yeah!"
    reona.say "I love the idea of you bedding all the ladies, [hero.name]."
    reona.say "Like, if my man's such an unstoppable stud, a lady-killer..."
    show reona flirt leftnormal
    reona.say "Oooh...that's so hot!"
    "I'm starting to like what Reona's suggesting here."
    "Really warming to the notion of being able to play the field."
    "But there's still a part of me that think's it's too good to be true."
    show reona surprised
    mike.say "So..."
    mike.say "Say I slept with my housemate [bree.name]?"
    reona.say "The blonde?"
    show reona flirt
    reona.say "Mmm...I'd want to know everything you did to her!"
    mike.say "Or how about Sasha?"
    show reona normal
    reona.say "The rock-chick?"
    show reona flirt
    reona.say "Now with her, I'd want you to film it for me!"
    "I'm getting the impression that there's no trap being set for me here."
    "That Reona really is giving me her blessing to sleep around as much as I like."
    show reona devious rightok leftback
    reona.say "I just want you to have fun, [hero.name]."
    reona.say "Life's too short to be wasted, yeah?"
    mike.say "Oh...yeah, Reona..."
    mike.say "I totally get where you're coming from."
    show reona happy
    "Reona nods and smiles, pleased to have finally got her message through."
    "But at the same time my mind is already starting to turn all of this over and over."
    "Sure, it's great to know that I can do what I want with who I want."
    "The only problem is that I'm not exactly an international playboy."
    "I have to have other offers on the table before I can take advantage of that freedom."
    "So I guess that means I'll need to be on the lookout for any chances that present themselves."
    return

label reona_event_05_dump:
    if reona.love.max < 120:
        $ reona.love.max = 120
    show reona
    "I've been wrestling with the revelation of just how liberated Reona is when it comes to sex."
    show reona angry
    "Policeman" "{color=#FF0000}♥♥♥♥♥♥♥♥♥♥NTR WARNING !!♥♥♥♥♥♥♥♥♥\n{color=#000000}If you rush to the bathroom you will see unwholesome sexual activity.\n{color=#FF0000}♥♥♥♥♥♥♥♥♥♥Are you ready?♥♥♥♥♥♥♥♥♥♥"
    $ result = renpy.display_menu([("Are you ready to see unwholesome sexual activity?  Yes", 1), ("No, In fact, I prefer to pretend nothing is happening.", 2)])
    if result == 2:
        menu:
            "I'll keep sleeping around, but you can't do the same!":
                $ reona.flags.cheating_agreement = "mc"
            "You can do what you want, but I have only eyes for you":
                $ reona.flags.cheating_agreement = "reona"
            "As long as we can both have fun everything is fine":
                $ reona.flags.cheating_agreement = "both"
            "I want an exclusive relationship. You, me and no others.":
                $ reona.flags.cheating_agreement = "neither"
        return
    "No...wait...\nThat's my bladder I can feel wanting to let go!"
    "Trying as best I can to just be cool with it and not allow the issue to become a big deal."
    "But no matter how hard I try, I don't seem to be able to just accept it and move on."
    "And my efforts to do so haven't escaped Reona's notice either, as I keep trying to avoid the subject."
    "So in the end, I guess she feels like she just has to have it out with me."
    "Which is a relief, as I'd just have had to raise it with her myself otherwise."
    show reona annoyed
    reona.say "[hero.name]..."
    reona.say "You're not cool with me sleeping with other people..."
    reona.say "Are you?"
    show reona normal
    "I feel a great sense of relief almost as soon as Reona says the words."
    "So much so that I can't help letting out a sigh before answering her."
    mike.say "Urgh..."
    mike.say "It's that obvious, huh?"
    show reona leftback rightopen
    reona.say "Yeah..."
    reona.say "It kind of is!"
    show reona normal
    mike.say "I thought that it'd help me being able to do it too."
    mike.say "But somehow it doesn't!"
    show reona pensive leftnormal rightnormal
    "Reona goes quiet for a moment, and in that time she almost looks thoughtful."
    "Which for her is a rare thing."
    "And that makes me doubly aware of just how seriously she's taking this thing."
    show reona interested
    reona.say "Hmm..."
    show reona pensive
    reona.say "I guess I did kind of spring it on you, [hero.name]."
    show reona annoyed
    reona.say "Most guys are super stoked when I tell them that."
    show reona leftback
    reona.say "And I thought you'd feel the same way too."
    show reona normal
    mike.say "I think that's part of the problem, Reona."
    mike.say "It's not that you want to have that freedom for yourself."
    mike.say "Or that you're willing to let me have the same."
    show reona embarrassed
    mike.say "I think the issue is that we didn't make that decision together."
    show reona shock
    "Reona blinks, as if that's something she never thought of before now."
    show reona devious
    "But then she nods her head."
    show reona embarrassed rightok
    reona.say "Okay, [hero.name]..."
    reona.say "Let's do that."
    reona.say "Let's decide what we want from each other."
    show reona normal
    mike.say "You..."
    mike.say "You mean right here and now?"
    show reona happy leftnormal rightnormal
    reona.say "Uh-huh..."
    reona.say "Let's do it!"
    "I nod my head too."

    "Finally feeling ready to sort this thing out once and for all."
    menu:
        "I'll keep sleeping around, but you can't do the same!":
            mike.say "The thing is, Reona..."
            mike.say "I like the idea of my being able to sleep around."
            mike.say "But the idea of you doing the same..."
            show reona shock
            show fx exclamation
            $ reona.love -= 2
            mike.say "That's something I don't like at all."
            "Reona blinks and shakes her head."
            reona.say "What?!?"
            hide fx
            show reona angry leftback rightopen
            reona.say "Don't you think that's kind of unfair?"
            reona.say "Why can't we both do it?"
            mike.say "Look, if you're fine with me sleeping around, that's one thing."
            mike.say "But I'm just not willing to share you with anyone."
            show reona surprised
            $ reona.love += 2
            mike.say "It's selfish, but I want you all to myself!"
            "Reona looks genuinely surprised at my explanation."
            show reona shy blush leftnormal rightnormal
            reona.say "You really mean that?"
            reona.say "You like me that much?"
            mike.say "Well, yeah, Reona..."
            show reona embarrassed
            $ reona.love += 2
            mike.say "In fact, I think I'm falling for you!"
            "That last admission is the thing that does it."
            "Reona puts a hand on her chest."
            "Almost like her heart's beating faster."
            show reona normal
            reona.say "Oh..."
            reona.say "Okay, [hero.name]."
            reona.say "It's a little different to what I'm used to."
            reona.say "But we can give that a try."
            $ reona.flags.cheating_agreement = "mc"
        "You can do what you want, but I have only eyes for you" if reona.sexperience > 0 and sum([npc.sexperience for npc in Person.all_people(ignore_hidden=False)]) == reona.sexperience:
            mike.say "The thing is, Reona..."
            mike.say "I'm fine with the idea of you being able to sleep around."
            mike.say "But the idea of me doing the same..."
            show reona surprised
            mike.say "Nah, that's not what I want at all."
            "Reona blinks and shakes her head."
            reona.say "Are you serious?!?"
            show reona embarrassed
            reona.say "Don't you think that's kind of unfair?"
            reona.say "Why can't we both do it?"
            mike.say "Look, it's not what I'm used to, but I think I can handle you doing it."
            mike.say "But I'm just not interested in any other girls, Reona."
            $ reona.love += 2
            mike.say "It's selfish, but I want you to be the only one."
            "Reona looks genuinely surprised at my explanation."
            show reona leftback righthold
            reona.say "You really mean that?"
            reona.say "You like me that much?"
            mike.say "Well, yeah, Reona..."
            show reona blush
            $ reona.love += 2
            mike.say "In fact, I think I'm falling for you!"
            "That last admission is the thing that does it."
            "Reona puts a hand on her chest."
            "Almost like her heart's beating faster."
            show reona normal leftnormal rightnormal
            reona.say "Oh..."
            reona.say "Okay, [hero.name]."
            reona.say "It's a little different to what I'm used to."
            reona.say "But we can give that a try."
            $ reona.flags.cheating_agreement = "reona"
        "As long as we can both have fun everything is fine":
            mike.say "This isn't what I'm used to."
            mike.say "But I think I can handle it."
            mike.say "So long as we're both on the same page, Reona."
            mike.say "We can't get jealous of each other sleeping with someone else."
            mike.say "It'll be hard for sure, but worth it."
            show reona happy
            "Reona looks genuinely pleased with my explanation."
            reona.say "You really mean that?"
            reona.say "You're going to give it a go?"
            mike.say "Well, yeah, Reona..."
            mike.say "I have a feeling that we're strong enough."
            mike.say "Because what we have is more than just a physical connection."
            show reona embarrassed blush
            $ reona.love += 2
            mike.say "In fact, I kind of think I'm falling for you!"
            "That last admission is the thing that does it."
            "Reona puts a hand on her chest."
            "Almost like her heart's beating faster."
            show reona normal
            reona.say "Oh..."
            reona.say "Okay, [hero.name]."
            reona.say "It's a little different to what I'm used to."
            reona.say "But we can give that a try."
            $ reona.flags.cheating_agreement = "both"
        "I want an exclusive relationship. You, me and no others.":
            mike.say "I know that this is kind of the way you role, Reona."
            mike.say "But I'd like you to try things my way, okay?"
            show reona sad
            reona.say "You mean..."
            mike.say "I mean that for as long as we're together..."
            mike.say "We only sleep with each other."
            mike.say "No fucking other people, yeah?"
            "Reona doesn't look convinced."
            show reona angry leftback rightopen
            reona.say "But why would I want to do that, [hero.name]?"
            reona.say "My way's a whole lot more fun."
            reona.say "And it's always worked out just fine for me."
            mike.say "Reona, I'm just not willing to share you with anyone."
            show reona surprised righthold
            mike.say "It's selfish, but I want you all to myself!"
            "Reona looks genuinely surprised at my explanation."
            show reona shy blush
            reona.say "You really mean that?"
            reona.say "You like me that much?"
            mike.say "Well, yeah, Reona..."
            show reona embarrassed
            $ reona.love += 2
            mike.say "In fact, I think I'm falling for you!"
            "That last admission is the thing that does it."
            "Reona puts a hand on her chest."
            "Almost like her heart's beating faster."
            show reona normal leftnormal rightnormal
            reona.say "Oh..."
            reona.say "Okay, [hero.name]."
            reona.say "It's a little different to what I'm used to."
            reona.say "But we can give that a try."
            $ reona.flags.cheating_agreement = "neither"
    return
