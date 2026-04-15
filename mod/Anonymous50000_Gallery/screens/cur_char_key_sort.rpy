screen cur_char_key_sort():
    tag menu

    add "mod/images/gallery.webp"

    frame:
        style "invisible_frame"
        minimum 1100,500
        maximum 1100,500
        align (0.5, 0.2)
        has vpgrid id "gallery_anonymous50000_test"
        xmaximum 1100
        ysize config.screen_height - 40
        rows 10
        spacing 10
        transpose False

        for keyname in Anonymous50000_var.gallery_anonymous50000_label_key_sort:
            textbutton keyname action [SetVariable("Anonymous50000_var.gallery_anonymous50000_selected_char", keyname), Function(saveSelectedChar, keyname), gallery_anonymous50000_init_chars(), ShowMenu("gallery_anonymous50000_char"), Function(Anonymous50000_file_facade.saveJSON)] xsize 140 style "story_type_button"

    button style "return_arrow_button" action [ShowMenu("gallery_anonymous50000_main")] tooltip ""


label wh0r3_h4r3m:
    $ game.room = "nightclubbar"
    scene bg nightclubbar
    if reona.love.max < 120:
        $ reona.love.max = 120
    $ reona.love = 121
    $ reona.sexperience = 3
    if lexi.love.max < 120:
        $ lexi.love.max = 120
    $ lexi.love = 121
    $ lexi.sexperience = 3
    show reona
    "I've been wrestling with the revelation of just how liberated Reona is when it comes to sex."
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
        "You can do what you want, but I have only eyes for you":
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
    $ game.room = "date_nightclub"
    scene bg date_nightclub
    "When you're feeling stressed and strung out, there's no better way to relax than dancing your troubles away."
    show dance lexi with fade
    "And they're guaranteed to disappear that much more quickly if you make sure that Lexi's your dancing partner."
    "Before we came to the club tonight, my head was filled with nothing but worry and negative thoughts."
    "But now the only thing on my mind is the sight of Lexi, shaking her assets in front of me for all she's worth!"
    "Sure, she's never going to be able to help me with the deeper quandaries and philosophical problems in life."
    "Yet the way she's wiggling her ass and shaking her chest right now, I'm hardly too concerned!"
    hide dance
    show lexi b annoyed nophone at center, zoomAt(1.5, (640,1040))
    with fade
    lexi.say "Are you gonna look me in the eyes even once tonight?"
    mike.say "Huh..."
    mike.say "What did you say, Lexi?"
    show lexi angry
    lexi.say "Ah, never mind."
    lexi.say "I ain't getting turned on by your face either!"
    "I'm about to ask Lexi just what she means by that."
    "But then I feel the sensation of someone tapping me on the shoulder."
    "On sheer instinct, I turn around to see who it could be."
    hide lexi
    show reona leftback rightopen
    "I'm surprised to see Reona standing behind me."
    "From the look on her face, she's seen that I'm here with Lexi."
    "And she looks more than a little intrigued by that fact."
    reona.say "Hey there, [hero.name]..."
    show reona rightnormal leftnormal
    reona.say "Who's your friend?"
    show reona at left with ease
    show lexi at right5 with easeinright
    "I look from Reona to Lexi."
    "And I can see that the interest is definitely mutual."
    lexi.say "Oh my god..."
    lexi.say "I was gonna ask the same thing!"
    "From the way things are going, I need to make the introduction."
    "And quickly, before they decide too cut me out of the equation!"
    mike.say "Reona, this is Lexi."
    mike.say "Lexi, this is Reona."
    mike.say "I...she...we're..."
    show lexi happy
    show reona happy
    "As one, Reona and Lexi laugh at my being tongue-tied."
    show reona leftback
    reona.say "Oh, [hero.name]..."
    lexi.say "Tell me about it!"
    lexi.say "He can't even say the words."
    show reona rightopen
    reona.say "It's okay - we're both girls you're fucking at the same time."
    reona.say "Isn't that right, Lexi?"
    show lexi wink
    lexi.say "You know it is!"
    reona.say "Mmm..."
    reona.say "I would love to have a go at that!"
    hide reona with easeoutleft
    "With that, Reona turns on her heel and walks away."
    "As I watch her go, Lexi takes hold of my hand."
    show lexi at center with ease
    lexi.say "For the record, [hero.name]..."
    lexi.say "The feeling is mutual!"
    $ DONE["whore_harem_event_01"] = game.days_played
    # $ Harem.join_by_name("band", "sasha", "kleio", "anna")
    # $ Harem.join_by_name("whore", "lexi") # whore_harem_event_06
    # $ Harem.join_by_name("whore", "reona") # whore_harem_event_07
    return

label bvf4nd_h4r3m: # purity_harem_event_01 complete harmony first
#    game\ch\harmony\events.rpy
#    "name": "harmony_event_01_religious",
#    "label": "harmony_event_01_religious",
#    "priority": 500,
#    "conditions": [
#        IsDone("harmony_event_10"),
#        IsNotDone("harmony_event_02_religious"),
#        IsDayOfWeek("123457"),
#        HeroTarget(IsActivity("ask_date")),
#        PersonTarget(harmony,
#            IsActive(),
#            MinStat("love", 140),
#            HasTrait("religious")
#    
#    "name": "harmony_event_03_religious",
#    "label": "harmony_event_03_religious",
#    "priority": 500,
#    "conditions": [
#        IsDone("harmony_event_02_religious"),
#        IsNotDone("harmony_event_04_religious"),
#        IsDayOfWeek("123457"),
#        HeroTarget(IsActivity("ask_date")),
#        PersonTarget(harmony,
#            IsActive(),
#            MinStat("love", 170),
#            HasTrait("religious")
#    
#    
#    InteractEvent(**{
#    "name": "harmony_event_05_religious",
#    "label": "harmony_event_05_religious",
#    "priority": 500,
#    "conditions": [
#        IsDone("harmony_event_04_religious"),
#        HeroTarget(
#            IsGender("male")),
#        PersonTarget(harmony,
#            IsActive(),
#            MinStat("love", 180),
#            HasTrait("religious")
#            ),
#        ],
#    "music": "music/roa_music/one_day.ogg",
#    "do_once": True,
#    })
#
#    Event(**{
#    "name": "harmony_event_06_religious",
#    "label": "harmony_event_06_religious",
#    "priority": 500,
#    "conditions": [
#        IsDone("harmony_event_05_religious"),
#        IsHour(13),
#        HeroTarget(
#            IsGender("male"),
#            Not(HasRoomTag("park"))
#            ),
#        PersonTarget(harmony,
#            Not(IsPresent()),
#            Not(IsHidden()),
#            HasTrait("religious"),
#            MinStat("love", 180),
#            Not(IsFlag("storyDelay")),
#            ),
#        ],
#    "music": "music/roa_music/one_day.ogg",
#    "do_once": True,
#    })
#
#    Event(**{
#    "name": "harmony_event_07_religious",
#    "label": "harmony_event_07_religious",
#    "priority": 500,
#    "conditions": [
#        IsDone("harmony_event_06_religious"),
#        IsDayOfWeek("7"),
#        HeroTarget(
#            IsGender("male"),
#            Not(IsRoom("church"))
#            ),
#        PersonTarget(harmony,
#            Not(IsHidden()),
#            HasTrait("religious"),
#            MinStat("love", 190),
#            IsRoom("church")
    
    $ game.room = "date_park"
    scene bg date_park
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
    #    IsDone("reona_event_07"),                IsRoom("date_park"),                HasRoomTag("park"),
    #    PersonTarget("reona",            Not(IsHidden()),            MinStat("love", 170),            MinStat("purity", 100),            MaxStat("sexperience", 0),
    #    PersonTarget("harmony",            MinStat("love", 170),            HasTrait("religious"),            MinStat("purity", 100),            ),
    #    Or(            PersonTarget("harmony",                MaxStat("sexperience", 0),
    #        And(                PersonTarget("harmony",                    MaxStat("sexperience", 1                IsDone("harmony_event_07_religious"),
    #    Or(            PersonTarget("harmony",                IsFlag("nodate", True),                HasRoomTag("park"),            PersonTarget("harmony",                OnDate(),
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

label g00d3v1l_h4r3m:
    $ game.room = "date_nudistbeach"
    # if harmony.love >= 150 and lexi.love >= 150:
        
    scene bg beach
    show lexi swimsuit normal zorder 2
    with fade
    "The weather was just so great today that Lexi and I had to come to the beach."
    "With the sun beating down on us like it is right now, we'd be crazy to be anywhere else."
    "In this heat, the only thing to do is strip down to a swimsuit and lie on the sand."
    "Well, in my case it's more like lie on the sand and stare at Lexi the whole time."
    "I mean, there's no way the weather can get hotter than she is!"
    show lexi happy
    "And Lexi seems to appreciate the attention too, loving the fact my eyes are on her."
    "The hips, the belly, the breasts..."
    show lexi wink
    "And not to mention the filthy smile on her beautiful face too."
    "It makes me wish I'd brought a hat to cover up my groin."
    "Because she's making me painfully hard right now!"
    lexi.say "Like what you see, huh?"
    show lexi flirt at center, zoomAt(1.5,(640,1040))
    lexi.say "You want to see some more?"
    "I'm about to nod, my tongue hanging out like a dog's."
    "But then I see something that draws my eye away from Lexi."
    "Of course it's another girl."
    "But one that's built in a very different way."
    "I see full thighs and buttocks, a curved belly and awesome breasts."
    "And by the time my eyes reach the girl's face, I know exactly who she is."
    show lexi surprised
    mike.say "Harmony!"
    show harmony swimsuit normal zorder 1 at right with easeinright
    harmony.say "Hi, [hero.name]..."
    harmony.say "Fancy bumping into you here at the beach!"
    "Harmony's standing on the sand a few feet away from Lexi and me."
    "Her hands are resting on her generous hips as she looks down at us."
    "And I can see from the look in her eye that she's more a little pleased to see me."
    show lexi annoyed at center, zoomAt(1.25,(420,920))
    lexi.say "Ahem!"
    show lexi angry
    lexi.say "Who the fuck is this, [hero.name]?"
    lexi.say "Some random slut you know?"
    show lexi annoyed
    show harmony sad
    "My eyes go wide as I turn to glance at Lexi."
    "I know that she's not the most polite or well-mannered girl I ever met."
    "But even so I can't quite believe what just came out of her mouth."
    mike.say "LEXI!"
    mike.say "Don't talk to Harmony like that!"
    "I'm expecting Harmony to be offended by Lexi's rudeness."
    show harmony normal
    "But if she is, then he doesn't seem to show it."
    show harmony at center, zoomAt(1.25,(860,920))
    "Instead, Harmony sits down on the sand right beside us."
    harmony.say "It's okay, [hero.name]."
    harmony.say "It takes a slut to know a slut."
    show harmony mean
    harmony.say "Right, Lexi?"
    "Lexi makes a huffing sound and narrows her eyes."
    show lexi angry
    lexi.say "I'm not just any slut."
    show lexi wink
    lexi.say "I'm an exceptional slut!"
    show harmony normal
    "Harmony raises her eyebrows at Lexi's outburst."
    "But then something seems to occur to her."
    harmony.say "You really think so, Lexi?"
    harmony.say "Because [hero.name] here would know."
    harmony.say "He's experienced what I can do first-hand."
    show harmony mean
    show lexi normal
    harmony.say "And you look like the kind to have given him everything on the first date!"
    "It doesn't take much for Lexi to rise to the bait."
    "And she sits up to look Harmony straight in the eye."
    lexi.say "You really want to take me on, bitch?"
    show lexi annoyed
    lexi.say "Because I guarantee that you'll lose!"
    "Harmony keeps on smiling as she turns her gaze to me."
    harmony.say "What do you think, [hero.name]?"
    harmony.say "Are you up for it?"
    "Both of them are staring at me now."
    "My instinct is to say no, of course it is."
    "But I'm pretty sure they won't quit if that's my answer."
    mike.say "Urgh..."
    mike.say "Okay, okay..."
    mike.say "But you have to respect my decision, yeah?"
    mike.say "No holding it against me."
    show harmony normal
    harmony.say "Of course."
    show lexi normal
    lexi.say "You got it."
    lexi.say "But what is he going to judge us on?"
    harmony.say "Hmm..."
    harmony.say "How about giving oral?"
    lexi.say "Works for me."
    lexi.say "Okay, [hero.name], who gives the best head?"
    lexi.say "Me or double-butt here?"
    "I look from Lexi to Harmony and back again."
    "Christ...it looks like they're actually going to make me do it!"
    "So I shake my head and begin to recall the last time each of them went down on me."
    "And when I do that, there's only one possible answer..." 
        
        
    "There's no way I can choose between the two of them."
    "They both give blow-jobs that are out of this world."
    "But there's no way to compare them and decide which one's better."
    "And I can't just choose one of them for the sake of ending the argument either."
    "Because the moment I do, the other one is going to turn on me!"
    "Maybe if I'm honest about all of that, then they'll see reason?"
    mike.say "How can I choose between the two of you girls?"
    mike.say "You both have your own unique ways of giving head."
    mike.say "And on top of that, I can't remember every blow-job you gave me!"
    mike.say "So how am I supposed to compare them?"
    show harmony annoyed
    show lexi annoyed
    "Harmony and Lexi don't look very pleased with my answer."
    "And it looks like my efforts to call it a stalemate aren't going to work either."
    lexi.say "Well you should remember all the times I've blown you!"
    lexi.say "You should be grateful that I've even done it at all!"
    "For a moment Harmony looks like she's going to give me an ear-bashing too."
    "But then I see a thoughtful look spread over her face."
    "And I just know she's had an idea of some kind."
    show harmony normal
    harmony.say "If [hero.name] swears he doesn't remember, we can soon fix that."
    lexi.say "Huh?"
    show lexi normal
    lexi.say "What are you talking about?"
    harmony.say "All we need to do is take him over there..."
    "Harmony jerks her head towards some rocks a little way from where we're sitting."
    harmony.say "Make sure that nobody can see what we're doing..."
    "Suddenly, realisation seems to dawn on Lexi."
    lexi.say "Oh..."
    lexi.say "I get it!"
    show lexi flirt
    lexi.say "We drag him over there and give him oral!"
    "Harmony smiles and gives Lexi a nod."
    harmony.say "Exactly that, Lexi."
    show harmony blush
    harmony.say "I can't think of a fairer way to settle it."
    harmony.say "What do you think, [hero.name]?"
    show harmony normal
    show lexi normal
    "What do I think?!?"
    "Just a few seconds ago I was trapped between two angry girls."
    "But now they're asking me to let them compete to see who gives better head!"
    "Of course I'm going to think that's a great idea!"
    mike.say "Erm..."
    mike.say "Okay, girls."
    mike.say "I guess I can go along with that..."
    "I'm trying hard not to sound too enthusiastic as I agree to the competition."
    "Mainly because I'm worried that they might turn on me again if I look too eager."
    "What I need to do is keep their attention on the rivalry between them."
    "And off of the fact that I've gotten pleasure from them both in the past."
    "The plan seems to be working, as Harmony and Lexi each grab one of my wrists."
    "And together they unceremoniously haul me to my feet."
    "Then they waste no time in dragging me over to the nearby rocks."
    "Once we're behind them, I see that Harmony was right."
    "There's no chance of anyone seeing us back here."
    "We're in the shade, away from the sun and the sea."
    mike.say "Okay..."
    mike.say "How are we going to..."
    "Before I can finish, Harmony and Lexi yank down my trunks."
    "And then they kneel down in front of me, looking like they mean business."
    lexi.say "I think I should get to go first."
    show lexi happy
    lexi.say "Because we were on a date before you even showed up."
    harmony.say "We can't take turns at this!"
    show harmony annoyed
    harmony.say "We can't risk him not being able to go twice without a rest."
    show lexi normal
    lexi.say "So what in the hell are we going to do?"
    show harmony normal
    harmony.say "We have to work on him at the same time."
    "This said, Harmony looks up and into my eyes."
    harmony.say "Then you finish with whoever you think did the best."
    harmony.say "Okay, [hero.name]?"
    "I nod eagerly, keen to agree to anything if it'll get things started."
    mike.say "Sure thing, Harmony."
    mike.say "I'll make my choice before I shoot my load!"
    "Harmony and Lexi both nod at this."
    "Which I guess is as close as they're going to get to a sporting handshake."
    "I'm expecting Harmony to signal that it's time to go for it."
    "Or that they'll both wait for me to tell them to begin."
    "But instead the pair of them just fall on me at the same moment."
    scene goodevil bj with fade
    "What follows is perhaps the strangest blow-job I've ever had."
    "Harmony and Lexi jostle for position, trying to push each other out of the way."
    "But at the same time they're both trying to get at my cock too!"
    "In the end, Harmony's the one that gets to the head first."
    show goodevil bj suck left
    "And she smiles up at me as she takes it into her mouth."
    "Normally she'd have taken her time, but here she just wants to get hold of it."
    "Not to be outdone, Lexi goes lower and starts to suck on my balls."
    "Like I said, there's no slow build-up here, they just go for it."
    "Which means that I'm jolted into the thing along with them."
    "And straight away I'm reminded of just how hard it's going to be to choose a winner."
    "Because Harmony and Lexi are pretty much evenly matched."
    "Lexi's got tons of experience at this kind of thing, making her a real pro."
    "But all those years of repression have turned Harmony into a kind of sexual savant!"
    "And it's a real shame that the two of them feel they have to compete."
    "Because with them working different parts of me, their efforts are complementing each other nicely."
    "As they get into the act, it seems I might be getting even luckier."
    "And that's thanks to Harmony and Lexi seeming to concentrate on pleasing me."
    "You know, rather than pushing each other aside?"
    "While Harmony is swallowing my cock, Lexi is playing with my balls."
    "And more than once I swear that I see them actually swap places."
    show goodevil bj suck right
    "Something they manage to pull of without getting in each other's way."
    show goodevil bj suck left
    "In fact, it's getting hard for me to remember which one of them is where."
    show goodevil bj suck right
    "More than once I close my eyes with my cock in Lexi's mouth."
    show goodevil bj suck left
    "And when I open them again, I see Harmony in her place!"
    "But which one of them is doing better?"
    "I know that I'm going to have to make a decision soon."
    "Because I can't take much more of this!"
    menu:
        "Cum on Harmony":
            "The next time I look down and see my cock in Harmony's mouth, that seals the deal."
            show goodevil bj suck left
            "I can't hold on any longer, and it seems like she's the one that's got me to this point."
            "So I just let myself go and do what come naturally."
            menu:
                "Cum in her mouth":
                    "I don't even think about pulling my cock out of Harmony's mouth."
                    with vpunch
                    "I just shoot my load straight down her throat instead!"
                    show goodevil bj suck left cum inmouth with vpunch
                    "Harmony's eyes go wide with surprise, but then she realises what's happening."
                    with vpunch
                    "And she swallows every drop without losing a beat."
                "Cum on her face":
                    "At the very last moment, I pull my cock out of Harmony's mouth."
                    "She gasps as it happens, but then immediately begins to squeal."
                    show goodevil bj facial left cum cumshot with vpunch
                    "And that's because streamers of warm, sticky cum are painting her face."
                    with vpunch
                    "All the same, Harmony kneels there until I'm done."
        "Cum on Lexi":
            "The next time I look down and see my cock in Lexi's mouth, that seals the deal."
            show goodevil bj suck right
            "I can't hold on any longer, and it seems like she's the one that's got me to this point."
            "So I just let myself go and do what come naturally."
            menu:
                "Cum in her mouth":
                    "I don't even think about pulling my cock out of Lexi's mouth."
                    with vpunch
                    "I just shoot my load straight down her throat instead!"
                    show goodevil bj suck right cum inmouth with vpunch
                    "Lexi's eyes go wide with surprise, but then she realises what's happening."
                    with vpunch
                    "And she swallows every drop without losing a beat."
                "Cum on her face":
                    "At the very last moment, I pull my cock out of Lexi's mouth."
                    "She gasps as it happens, but then immediately begins to grin."
                    show goodevil bj facial right cum cumshot with vpunch
                    "And that's because streamers of warm, sticky cum are painting her face."
                    with vpunch
                    "All the same, Lexi kneels there until I'm done."
                    with vpunch
                    "And her cheeks are steaked with the stuff."
    "Afterwards, I pull up my shorts, suddenly aware of the fact we're out in public."
    "Harmony and Lexi are still sitting on the ground, panting and eyeing each other."
    "But I think I can see something new in their eyes as they do so."
    "Am I going mad, or is there some kind of weird respect growing between them?"
    #$ game.flags.goodevil_delay = TemporaryFlag(True, 2)
    #IsFlag("goodevil_delay", False),),
    
    $ Harem.join_by_name("goodevil", "harmony", "lexi")
    $ DONE["harmony_lexi_showdown"] = game.days_played
    
#        PersonTarget(lexi,            Not(IsHidden()),            MinStat("love", 135),            MinStat("lesbian", MIN_LES_GIRL_SEX),            ),
#        PersonTarget(harmony,            Not(IsHidden()),            MinStat("love", 135),            MinStat("lesbian", MIN_LES_GIRL_SEX),    ("work", "workhard", "work_personal", "workhard_personal")
    
    $ game.room = "street"
    scene bg street
    
    call goodevil_harem_event_01
    
    mike.say "I go to meet Anna, Kleio and Sasha for a 'hot coffee'"
    kleio.say "Do you want to get together with Anna and Sasha and have some fun?"
    anna.say "I'd love to."
    sasha.say "Let's go in my room"
    scene bg bedroom3
    mike.say "Altogether in Sasha's bedroom, all of us eagerly stripping off our clothes."


    $ DONE["goodevil_harem_event_01"] = game.days_played
    # amy_join_band_harem
    # "conditions""band_harem_amy_event_08", "band_harem_amy_event_09", "band_harem_amy_event_10"anna, kleio, sasha .flags.amy_accepted >= 2
    return
