label minami_use_condom:
    $ result = randint(1, 4)
    if result == 1 and game.room == "bedroom1":
        "I pause just long enough to reach over and grab a condom from the beside table."
        "Minami watches in apparent fascination as I tear open the packet and slide it on."
        "I guess I should be grateful that she takes the action as a chance to stare at my cock in anticipation."
        "Especially when some girls would be annoyed at the delay in getting down to it."
    elif result == 2 and game.room == "bedroom1":
        "But that doesn't mean that I'm not going to play it safe."
        "And so I pause as I reach for a condom on the bedside table."
        minami.say "Hurry up, big bro!"
        minami.say "Urgh..."
        minami.say "What's taking so long?"
        "Minami glances back over her shoulder."
        "And I hold the condom up for her to see."
        "Immediately her attitude changes as she comprehends the reason for the delay."
        "But all the same, she nods eagerly to hurry me along as I put the thing on."
        "That done, we're ready to go."
    elif result == 3 and game.room == "bedroom1":
        "Even so, we can both wait a couple more seconds while I make sure there are no unfortunate accidents."
        "Without moving Minami an inch, I grab a condom from the bedside table and hand it to her."
        "She takes it without needing to be told what to do, tearing the packet open with her teeth."
        "I swear that she almost licks her lips as she smooths it down and onto my cock."
    else:
        "But I have to make sure we play it safe."
        "So I hold up a hand to stop Minami in her tracks."
        mike.say "Wait a minute, Minami."
        mike.say "We should use some protection."
        "Minami looks at me and blinks, like it'd totally slipped her mind."
        "Then she nods, urging me to take care of it as soon as I can."
        "I take the hint, grabbing a condom and slipping it on in record time."
        "That done, we're ready to go."
    return







label minami_warn_condom:
    $ result = randint(1, 3)
    if result == 1:
        minami.say "Big bro..."
        minami.say "Isn't it about time you..."
        minami.say "Well...put something on?"
    elif result == 2:
        minami.say "Oh...wait a minute, big bro!"
        minami.say "We should use a condom!"
        "I stop, dead in my tracks."
        "My cock a fraction of an inch from Minami's pussy!"
    else:
        minami.say "Mmm..."
        minami.say "That's gonna feel SO good inside of me!"
        minami.say "If you use a condom, that is..."
    return

label minami_force_condom:
    $ result = randint(1, 3)
    if result == 1:
        "I pause just long enough to reach over and grab a condom that Minami plucks from among her discarded clothes."
        "She watches in apparent fascination as I tear open the packet and slide it on."
        "I guess I should be grateful that she took the time to think ahead."
        "Especially when some girls would leave that totally up to the guy."
    elif result == 2:
        minami.say "Don't worry, big bro."
        minami.say "I've got one in my purse!"
        "Minami hops off the bed and begins to rummage through her things."
        "She quickly finds the condom and clambers back up in front of me."
        "Minami nods eagerly to hurry me along as I put the thing on."
        "That done, we're ready to go."
    else:
        minami.say "Lucky for you I thought ahead!"
        "Minami produces a condom from somewhere, leaving me baffled as to where she was hiding the thing."
        "She takes the lead then, tearing the packet open with her teeth."
        "I swear that she almost licks her lips as she smooths it down and onto my cock."

    return

label minami_mad_condom:
    $ result = randint(1, 3)
    if result == 1:
        mike.say "Huh?"
        mike.say "Minami, you can't be serious?!?"
        minami.say "Why in the hell not, big bro?"
        mike.say "We're stepbrother and sister, breaking all the rules and getting it on."
        mike.say "I thought we were too wild and crazy to bother with a condom!"
        minami.say "Well, if that's the case, then you'll just have to be wild and crazy with your hand tonight!"
        "And with that, Minami wriggles out from under me and starts to get dressed."
    elif result == 2:
        mike.say "Aw..."
        mike.say "Do we have to, Minami?"
        mike.say "I can just pull out at the end, yeah?"
        minami.say "No way, big bro!"
        minami.say "No protection means no pussy!"
        minami.say "Hmph!"
        "Minami hops off the bed and begins to get dressed."
        "I know there's no point trying to argue with her."
        "She's made up her mind, and that's the end of it."
        "Looks like I just blew my chances and booked myself a night alone!"
    else:
        mike.say "Aw, come on, Minami!"
        mike.say "I thought you were the crazy, wild type?!?"
        minami.say "Yeah, well..."
        minami.say "It's pretty hard to keep that up with a kid in tow!"
        "With that, she clambers off of me and starts to get dressed again."
        minami.say "No condom on you means no cock in me."
        minami.say "Let me know when you've gotten that into your thick head, big bro."
    return
return

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
