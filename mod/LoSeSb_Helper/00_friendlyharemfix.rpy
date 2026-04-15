# Ilovekatz19 https://f95zone.to/posts/17768696
#     KSEN2006 said:    1. Reona can get pregnant now?
# Yes, at 0-33 purity she insist on an abortion, at 34-66 she's unsure what she wants but keeps it if you tell her to, and 67+ she insists on keeping it.
#     KSEN2006 said:    2. Is there a command to call Camila even though Kylie isn't in jail? # With my recent exertion into figuring out how the Calendar works, I think 
# I've figured out a better way of making events play when they realistically shouldn't haven't had much of a chance to test it yet, 
# but here's a command I've stitched together that should create an appointment that when you do it will play her first event.
# hero.calendar.add(game.days_played + x, LabelAppointment((9, 22), ["camila"], "Camila's first event", "camila_event_01")) 
# (replace x with how many days you wish to wait till the appointment.) # This should have her first event trigger when you go to the appointment this command sets up,
# but as I said above I haven't done much testing yet so # contact me if anything doesn't end up working.
# LazyEyeOzzyhttps://f95zone.to/posts/17769420
#     Ilovekatz19 said:      With my recent exertion... # renpy.call("<label>") doesn't work if you just want to trigger the event?
# Ilovekatz19 https://f95zone.to/posts/17769711
#     LazyEyeOzzy said:     renpy.call("<label>") doesn't work if you just want to trigger the event?
# It works, but for some reason when done that way and I try to open the console during the event it's canceled, 
# the method I suggested above uses the appointment system to trigger the event meaning you can open the console during the event. 
# This is useful because some events have a variable that's reset to some kind of base sate (score = 0 or something like that) # and changes during the event 
# and at the end the variable determines the outcome of the event, this means that if I were to say use the command you've provided 
# I would be unable to use the console to cheese the event outcome.
# LazyEyeOzzy https://f95zone.to/posts/17770027
#     Ilovekatz19 said:    It works, but for some reason...
# It creates a new context to run in, though I'm not sure why that would affect the console. May be some Ren'Py magic under the hood I'm not aware of. 
# Changes to persistant storage should work though. renpy.jump(...) may be an alternative, but I'm not sure where you'll end up after it's done. 
# There are some other options I can think of, but none that are purely console-based which was the whole point. 
# Otherwise you may as well do a proper solution, like a button in the GUI. # TLDR: if appointments from the console works, go with that.
# # LazyEyeOzzy   https://f95zone.to/posts/17770396  #  Attachments #     00_DebugCall.rpy #     1.2 KB #     Hey there #  "icon": "cheat",
# # In fact... #  Put in "game" folder, go to your bedroom, push the jester icon button, type in label to jump to, and press enter. 
# # Should act just like as if the event was triggered normally. # #  Don't know if it's of use to anyone, but it's an alternative to messing with the console. # # 
init python:
    Activity(**{
        "name": "debug_call_activity",
        "display_name": "Call label by name",
        "label": "debug_call_activity",
        "rooms": { "bedroom1", "bedroom4" },
        "icon": "hike",
        "conditions": [
            Or(
                HeroTarget(
                    IsGender("male"),
                    IsRoom("bedroom1"),
                ),
                HeroTarget(
                    Not(IsGender("male")),
                    IsRoom("bedroom4"),
                ),
            ),
        ],
    })

screen label_input(prompt):
    tag menu
    modal True
    # add "mod/images/gallery.webp"
    zorder 200
    style_prefix "confirm"

    frame:
        style "invisible_frame"
        # xysize 545, 130
        align (0.5, 0.5)
        has vbox
        textbutton "       Enter the label name:       ":
            xalign 0.5 # 0.05
            text_size 30
            text_color "#00688c"
            background Frame("gui/pname_box.png", Borders(15, 15, 15, 15), tile=gui.frame_tile)
        frame:
            align (0.05, 0.5)
            xysize 988,69 # 1188,80 # 450,60
            background Frame("gui/prompt/prompt_box.png", Borders(40, 40, 40, 40))
            input default "":
                yalign 0.5 #
                value VariableInputValue("target_label")
                # allow "0123456789abcdefABCDEF" #
                exclude "*{}[]()"
                size 48 # 30 # 20
                color "#FFF" # "#00688c" Blue Lagoon
                # length 34
                # ypos -20
                focus True
                copypaste True

            textbutton " Start!! ":
                style "custom_button"
                action Return(target_label)
                align (0.95, 0.97)
                keysym ('K_RETURN', 'K_KP_ENTER')

label debug_call_activity:
    $ target_label = ""
    call screen label_input("Enter the label name:")
    $ target_label = target_label.strip()
    
    if target_label and renpy.has_label(target_label):
        call expression target_label from _call_debug_call_activity_2
    else:
        "Unknown label [target_label]"
    return
# LazyEyeOzzy  https://f95zone.to/posts/17822524/reactions  # Alternatively, you can test the quick and dirty fix I made and attached. # 00_friendlyharemfix.rpy
# Okay, on closer inspection, I think someone forgot to negate the call in the event condition. 
# I didn't notice it at first, but the function actually checks if her experience is less than the provided value. 
# I read some context for its use just to make sure I wasn't missing anything, and yeah, that seems to be the case and intentional as well.
# The problem is that this particular event uses it as a condition, and doesn't negate the result of it like it does in some other places,
# so basically it calls the function with the parameter set to 10, which returns false because her experience is greater than that.
# What the dev can do:    Add a "not" to the condition in the event definition. # What you can do:    Use console, Universal Ren'Py Mod, or method of choice to set her sexperience lower.
# You'll also need to alter a second flag which can otherwise mess things up for you as well: emma.flags.sexperience = 0emma.flags.loose = 0. 
# init 999 python:    fixed 258
#    ev = BaseEvent.find("emma_samantha_threesome")
#    for cnd in ev.conditions[:]:
#        if isinstance(cnd, RawChecker) and cnd._expression == "emma_size_limit_calc(10)":
#            cnd._expression = "not emma_size_limit_calc(10)"
# Tiffa Adill https://f95zone.to/posts/17559928/reactions May 12, 2019 53 384 Jul 17, 2025Add bookmark #43,197 Storm4n said: about bebriitis
# is it possible to summon or add Camila to the game without getting Kylie in prison? I have a soft heart for yanderes but
# I'm also an annoying completionist and need to get all the girls, is there a mod like the Bree Maid/Gamer one? Click to expand...
# Attachments 00_breemod.rpy 1.1 KB Views: 0 00_camilamod.rpy 352 bytes Views: 0 Reactions: Carloschacal2, mams3425, Ilovekatz19 and 2 others
# Shay Cormac https://f95zone.to/posts/17791602/react?reaction_id=1
# Maybe someone can help me understand something in the code that's bugging me so much I can't move forward.
#  There are a handful of Bree events (in the Maid path), that use if bree.flags.mikeNickname: statements.
#  This would be fine and all, it makes sense, and I am guessing she was meant to use "Master" in the [hero.name] variables in those sentences...
#  But the earliest event (bree_event_06b) is capped at Love 55 (110) and Submission 50, which does give access to the "Command" feature and you can set other "nicks",
# but obviously not "Master" or even "Daddy" yet. #  I guess if you mod and play the Gamer path events first then "Daddy" could be unlocked at least,
# albeit it doesn't seem to fit as well with the dialogue? And it's a mod to the original structure of events?
#  -  Trying to play the event without triggering those sentences from Bree breaks immersion, because the "hero" (Mike) keeps reacting to things shedoes not say (?).
#  -  Also there is one line in the event where [hero.name] is not used and instead the word Daddy is used directly.
#  Either there's something obvious I can't figure out, or (less likely) this is some kind of oversight in writing/development. # 
# Ilovekatz19 https://f95zone.to/posts/17790921
# KSEN2006 said:    Can this command be applied to other people?    Click to expand...
# Yes, I think I have a grasp on each of the command's parts, definitely one of the more complex of the commands I've posted.
# Spoiler: Here's the calendar snippet from the update to the console command list I'll be posting soon.  
# hero.calendar.add(game.days_played + x, LabelAppointment((y, z), ["name"], "notes", "event_name"))
# x is how many days you wish to wait for the appointment. # y, z is the what time the appointment is at with y being the min and z being the max
# name is who this is tied to, but you can leave it blank (this part is only important if you need to mass cancel a bunch of appointments)
# notes can be anything, including blank.
# event_name is which event will trigger when you attend the appointment and uses the name used in the code.
# hero.calendar.add(game.days_played + x, DateAppointment(y, name)) (Replace x with how many days you want to prepare for the date. 
# Replace y with what hour you want the date to start (note values 0-13, 18, and 19 results in the date ending as soon as it starts). 
# Replace name with the name of the character (lowercase) you wish to take on a date)
# hero.calendar.find_and_remove(label="event_name") (replace event_name with the name of the event tied to the appointment you wish to have removed)
# hero.calendar.find_and_remove(girl="name") (replace namewith the name of the character who's appointments you wish to have removed 
# (removes all of them yes even the ones tied to more than one character))
# LazyEyeOzzy https://f95zone.to/posts/16107794/reactions Oct 14, 2022 34 28 Feb 4, 2025 Add bookmark #41,750 
# Well, here's my humble contribution to the modding community after playing around with Python a couple of hours for the first time.
# As I'm completely new to Python and to the game code, I leave no guarantees here, and it can probably be done better if you know what you're doing. Use at your own risk.
# Thanks to whoever made the Bree gamer/maid mod, which I used as a reference for the event lookup.
# TLDR: It's two separate mods, one to set fertility of girls to 100% instead of a monthly cycle, and another to prevent Kylie from relapsing after
# you've completed her redemption path (with taming harem support). Just put them in the "game" folder with the rest of the .rpa files.
# If you want to see what they do, you can just open it them up in notepad. More details below... 
# The first is a simple change to the fertility property which basically makes it always 100%, unless on the pill in which case it's 0%.
# Originally it was just 100% since the rest of the code looked like it'd handle the contraceptive scenario, but after some testing it resulted in pregnancy
# in some situations anyway that I'm not sure why (for Palla specifically), so either it's a base game issue that gets exaggerated by the 100% fertility,
# or there's something going on that I don't understand. Either way, should not make a difference, and you should be able to disable pregnancy
# through the in-game contraceptive policy as per usual.
## init 999 python:
#  @property
#  def newFertility(self):
#    if self.flags.pill:
#        return 0
#    else:
#        return 100
#  Girl.fertility = newFertility
# The second does two things, which is to add an event to lock Kylie's yandere max and current to 0 after you have completed the
# redemption path (just interact with her one more time after the final conversation that sets her max love to 100, without getting her yandere to 25+ before),
# and to remove the yandere >= 25 requirement for initiating the taming harem which would otherwise prevent that from forming without knocking her back to the yandere path.
# I have not tested this one extensively, but it seems to work for the expected cases at least, and I don't think there are any further events that can trigger
# without her yandere being increased beyond the max cap (unless you use the console or something, in which case you're on your own).
# Locking Kylie yandere might screw up saves, but I think it should only trigger after her story is completed (minus the potential relapse, which will be disabled).
## init 999 python:
#   #Remove 25 min yandere requirement from taming harem initiation
#   ev = BaseEvent.find("kylie_attack_ayesha")
#   for cnd in ev.conditions[:]:
#      if isinstance(cnd, PersonTarget) and cnd.id == "kylie":
#         for chk in cnd.checkers[:]:
#            if isinstance(chk, MinStat) and chk._stat_name == "yandere":
#               chk._value = 0
#   #Add interaction event after Kylie's last redemption route event
#   InteractEvent(**{
#      "name": "kylie_event_99",
#      "label": "kylie_event_99",
#      "duration": 1,
#      "conditions": [
#        IsDone("kylie_event_10a"),
#        PersonTarget(kylie,
#          IsActive(),
#          MaxStat("yandere", 24),
#          Not(IsFlag("schedule", "jail")),
#        ),
#      ],
#      "music": "music/roa_music/dreamy.ogg",
#      "do_once": True,
#   })
##Remove any yandere and set max to 0 to prevent relapse (>=25)
# label kylie_event_99:
#   #show kylie smile
#   #kylie.say "I'm cured!"
#   $ kylie.yandere.max = 0
#   $ kylie.yandere -= 100
#   return
#Attachments 00_fertilitymod.rpy 176 bytes Views: 0 00_kyliemod.rpy 1 KB Views: 0 Like Reactions: Pdiant and jhose15xs
