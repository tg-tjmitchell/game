label emma_event_09_do_what_mod:
    emma.say "But um...what should we do about it?"
    menu:
        "We should explore it":
            if emma.love.max < 120:
                $ emma.love.max = 120
            mike.say "We should explore it, and see where it goes."
            if emma.flags.samgirlfriend:
                show emma angry
                emma.say "We can't! You're with Sam! I could never hurt her."
                mike.say "What if I wasn't?"
                emma.say "If you hurt her, so help me, fate or destiny or whatever, I will never forgive you."
                mike.say "I like that about you. Don't worry."
                # $ emma.flags.talktosam = True
                hide emma
                call emma_event_09_callsam_mod
            else:
                emma.say "I guess we could, maybe. A little. One step at a time, right? Take it slow and see what, um. What happens, I guess?"
                mike.say "Okay!"
                $ emma.flags.nodate = False
                $ emma.flags.nokiss = False
        "Nothing":
            mike.say "Look, we shouldn't do anything about it."
            show emma sad
            "Emma looks disappointed, but at the same time, almost kind of relieved."
            emma.say "Yeah, I guess you're right. We really should just...pretend this never happened."
            mike.say "It's a deal."
    return

label emma_event_09_callsam_mod:
    play sound cell_vibrate
    $ result = renpy.call_screen("smartphone_choice", "Samantha")
    if not result:
        $ hero.cancel_event()
        $ samantha.love -= 5
        return

    if samantha.flags.nickname == "cupcake":
        mike.say "Hi, Cupcake!"
    else:
        mike.say "Hi, Sam!"
    samantha.say "Hi, [hero.name]. You got a sec to talk?"
    mike.say "Sure, I always have time for you!"
    samantha.say "Yeah, thanks. I guess, I..."
    "Her voice trails off, and for a second I start to think that the call got cut off somehow."
    if samantha.flags.nickname == "cupcake":
        mike.say "Cupcake? You still there?"
    else:
        mike.say "Sam? You still there?"
    samantha.say "Yeah, [hero.name], I'm still here. So, um. I had a nice chat with Emma."
    mike.say "Oh?"
    samantha.say "I..."
    # if samantha.is_girlfriend:
    samantha.say "Do you love me?"
    "The tone of her voice is incredibly insecure. She's upset. And she needs reassurance. Of course, there could be an opportunity to get something going with Emma here, too."
    menu:
        "Of course":
            mike.say "Of course I do!"
            samantha.say "You do? Because...I just...I mean, you and Emma."
        "I don't, really (samantha breakup)":
            if samantha.flags.nickname == "cupcake":
                mike.say "Cupcake, I...I'm sorry, but I don't think I do."
            else:
                mike.say "Sam, I...I'm sorry, but I don't think I do."
            "Sam bursts into tears on the other side of the phone."
            if samantha.flags.nickname == "cupcake":
                mike.say "Hey! Cupcake, don't do that!"
            else:
                mike.say "Hey! Sam, don't do that!"
            samantha.say "Fuck you, [hero.name]! And stupid Emma and your stupid roommates and all of you!"
            samantha.say "I never want to see you again!"
            $ samantha.breakup()
            "And then the connection drops."
            return
    samantha.say "Look, I know that I sprang that boyfriend thing on you, and you didn't actually agree to it."
    mike.say "I guess...is that what this is about?"
    samantha.say "I just want clarity about you and me. Especially with what's going on between you and Emma."
    mike.say "What do you think is between me and Emma?"
    samantha.say "She's clearly in love with you."
    "I take a deep breath before answering that."
    mike.say "Look, yes. There's this weird connection with us."
    samantha.say "I see."
    mike.say "No, you don't, it's not what you think."
    samantha.say "Uh huh."
    mike.say "Seriously! Okay look, when you introduced me to Emma, I already kind of knew her. Except I didn't. Because I'd had multiple dreams about her."
    mike.say "Except I'd never seen her before in my life."
    mike.say "And then I found out she also was dreaming about me, but had never seen me before either."
    mike.say "So we decided to test it. And we had the same dream. About each other."
    mike.say "I don't know what it means!"
    samantha.say "Yeah. That's what she told me, too."
    mike.say "So."
    samantha.say "Are you in love with her?"
    mike.say "I don't know! I don't think so. I mean, I barely know her. We've chatted a bit, and watched some anime together, and it was fun."
    samantha.say "Do you need me to...get out of the way?"
    menu:
        "No!":
            mike.say "No, absolutely not. This isn't about you and me."
            samantha.say "But it's going to get in the way of us."
            "I let out a long sigh. It's not like she's wrong."
            mike.say "What do {b}you{/b} want to do?"
            samantha.say "I want to eat a pound of chocolate and cry myself to sleep."
            mike.say "What? No! That's not okay!"
            "Now it's her turn to let out a long sigh."
            # if samantha.is_girlfriend:
            samantha.say "I don't want to lose you."
            mike.say "You won't."
            samantha.say "But Emma's a sweet girl, too."
            mike.say "She is."
            # else:
            samantha.say "I guess I was wrong about us."
            mike.say "No!"
            samantha.say "Then why didn't you agree I was your girlfriend?"
            mike.say "You took me by surprise!"
            samantha.say "I gave you time to think about it, but you still haven't said it."
            mike.say "Hey, I've just been a little scared, that's all."
            samantha.say "Mmm."
            mike.say "I'm ready to say it now."
            samantha.say "Really? Are you sure?"
            mike.say "Yes."
            samantha.say "But what about Emma?"
            mike.say "I honestly don't know."
            samantha.say "Let's talk more about this. Meet us both tomorrow in the bakery. Say around 14:00?"
            mike.say "Sure. I'll be there."
            $ hero.calendar.add(game.days_played + 1, LabelAppointment((14, 18), ["emma", "samantha"], "Meet with Sam and Emma", "emma_event_09_appointment", "emma_event_09_appointment_missed"))
            samantha.say "Ok."
            "There's a brief pause."
            samantha.say "Ok, bye."
        "I want to explore with Emma (samantha breakup)":
            if samantha.flags.nickname == "cupcake":
                mike.say "I...I hate to say this, Cupcake, but I want to explore this more with her. I can't ignore it."
            else:
                mike.say "I...I hate to say this, Sam, but I want to explore this more with her. I can't ignore it."
            samantha.say "I see."
            mike.say "I don't want to hurt you."
            # if samantha.is_girlfriend:
            samantha.say "But you did."
            if samantha.flags.nickname == "cupcake":
                mike.say "I...I'm sorry, Cupcake. I didn't mean to."
            else:
                mike.say "I...I'm sorry, Sam. I didn't mean to."
            samantha.say "So am I."
            $ samantha.breakup()            # else:
            samantha.say "That must be why you didn't...we didn't..."
            mike.say "Maybe it was some kind of destiny?"
            samantha.say "Do you believe in fate?"
            mike.say "Before, I would've said no. But now? I'm seriously thinking about it."
            samantha.say "Mmm."
            mike.say "Look. What do {b}you{/b} want?"
            "Sam lets out a long, defeated sigh."
            samantha.say "I just want you to be happy, [mike.name]. I guess that isn't with me."
            "Oof."
            samantha.say "I...I'll tell her. I'll make sure it's okay."
            $ samantha.flags.friendzone = True
            $ emma.flags.samok = True
            samantha.say "I'll see you around, right?"
            mike.say "Absolutely."
            samantha.say "Ok. Okay. Take care of yourself."
    "And then she disconnects."
    return
