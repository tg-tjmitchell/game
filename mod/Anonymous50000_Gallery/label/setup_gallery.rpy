label gallery_anonymous50000_setup:
    call gallery_anonymous50000_setup_game
    call gallery_anonymous50000_setup_hero
    call gallery_anonymous50000_setup_char_settings

    if persistent._hasattr("notifications"):
        $ persitempnotifications = persistent.notifications
    if persistent._hasattr("bear_attack"): # yes no
        $ persitempbear_attack = persistent.bear_attack
    if persistent._hasattr("bird_attack"):
        $ persitempbird_attack = persistent.bird_attack
    if persistent._hasattr("charm"):
        $ persitempcharm = persistent.charm
    if persistent._hasattr("difficulty"):
        $ persitempdifficulty = persistent.difficulty
    if persistent._hasattr("dog_attack"):
        $ persitempdog_attack = persistent.dog_attack
    if persistent._hasattr("fitness"):
        $ persitempfitness = persistent.fitness
    if persistent._hasattr("knowledge"):
        $ persitempknowledge = persistent.knowledge
    if persistent._hasattr("last_mc_female_name"):
        $ persitemplast_mc_female_name = persistent.last_mc_female_name
    if persistent._hasattr("last_mc_male_name"):
        $ persitemplast_mc_male_name = persistent.last_mc_male_name
    if persistent._hasattr("money"):
        $ persitempmoney = persistent.money
    if persistent._hasattr("mute_characters"):
        $ persitempmute_characters = persistent.mute_characters
    if persistent._hasattr("pregnancy_end"):
        $ persitemppregnancy_end = persistent.pregnancy_end
    if persistent._hasattr("pregnancy_notification"):
        $ persitemppregnancy_notification = persistent.pregnancy_notification
    if persistent._hasattr("room_display"):
        $ persitemproom_display = persistent.room_display
    if persistent._hasattr("sexperience"):
        $ persitempsexperience = persistent.sexperience
    if persistent._hasattr("shark_attack"):
        $ persitempshark_attack = persistent.shark_attack
    if persistent._hasattr("start_plus"):
        $ persitempstart_plus = persistent.start_plus
    if persistent.talk_subjects:
        $ persitemptalk_subjects = [elem for elem in persistent.talk_subjects]
    if persistent.skills: # dict
        $ persitempskills = copy.deepcopy(persistent.skills)
    $ persitempvalzer = True
    return

# bebriitis https://f95zone.to/posts/15065806/reactions Aug 23, 2022 13 20 Oct 11, 2024 Add bookmark #40,486
# Here's a mod that will enable both Bree paths (maid & gamer) at the same time regardless whether you have started one already or not.
# That includes meeting Kat if you already are on maid path (or have it finished). Just put attached 00_breemod.rpy file in the game folder.
# init 999 python:
  # BREE: do not disable gamer path on first maid path event
#  ev = BaseEvent.find("bree_event_05")
#  for cnd in ev.conditions[:]:
#    if isinstance(cnd, IsNotDone) and cnd.values == {"bree_event_04"}:
#      ev.conditions.remove(cnd)
  # BREE: do not disable maid path on first gamer path event
#    ev = BaseEvent.find("bree_event_04")
#    for cnd in ev.conditions[:]:
#        if isinstance(cnd, IsNotDone) and cnd.values == {"bree_event_05"}:
#            ev.conditions.remove(cnd)
  # BREE: do not fail gamer story on maid path
#  STORIES["bree_gamer"].outcomes.pop("failed", None)  
  # BREE: do not fail maid story on gamer path
#  STORIES["bree_maid"].outcomes.pop("failed", None)
#  def breemod_update_before_load():
    # BREE: make sure gamer story has not failed
#    if STORIES["bree_gamer"].outcome == "failed":
#      STORIES["bree_gamer"].outcome = None
#  def breemod_update_before_load():
    # BREE: make sure gamer story has not failed
#    if STORIES["bree_maid"].outcome == "failed":
#      STORIES["bree_maid"].outcome = None
#  config.after_load_callbacks.insert(0, breemod_update_before_load)
# Attachments 00_breemod.rpy 1.1 KB Views: 0 Expand Signature Love & Sex Second Base mods: Unlock NewGame+ & Gallery | Bree Gamer & Maid paths | Camila without Kylie
# Like Reactions: cygnus30, gargolot21, mams3425 and 9 others
# ustonetimer2 https://f95zone.to/posts/14164302/reactions  New Member May 16, 2024 5 67 Jul 1, 2024 Add bookmark #38,878
# The dev made a coding mistake in [v24.6.0a] with the shops resulting in game crash. here's a fix, just unpack into the root folder of your game.
# If the dev is reading this, you accidentally swapped items and clerk vars on the shopping call.
# Attachments game.zip 3.1 KB Views: 0 Like Heart Reactions: Dinotech, spinozum, ewafvirus and 2 others
# LazyEyeOzzy https://f95zone.to/posts/17451131 Oct 14, 2022 34 28 Jul 4, 2025 Add bookmark #43,093 ArturusMenks12 said:
# Is there a way to consistently trigger the pregnancy talk event? I do not mean the event once they are pregnant to keep the baby or not,
# but the one where you can touch / kiss the belly? So far I have only seen it once, with Samantha during a restaurant date, and have not been able to replicate it since. Click to expand...
# It's only allowed once per month (and they must be visibly pregnant and have >=60 love). You can try putting the attached file in the "game" folder and see if that works for you.
# It should remove the once per month condition (and instead add a once per day condition, but you can edit that out in notepad if you want).
# I only did some very minimal testing, but it seems to work, at least for new pregnancies.
# init 999 python:
#   ac = BaseActivity.find("belly_interactions_male")
#   ac.once_month = False
#   ac.once_day = True
# Attachments 00_pregnanyinteractionmod.rpy 126 bytes Views: 0
# bebriitis https://f95zone.to/posts/15318326/reactions Aug 23, 2022 13 20 Nov 9, 2024 Add bookmark #40,834
# Here's a simple mod to enable Camila regardless of what you do with Kylie.
# No editing or extracting of rpa files needed. Just put attached 00_camilamod.rpy file in the game folder.
# init 999 python:
#  # CAMILA: add without starting Kylie events
#  ev = BaseEvent.find("camila_event_01")
#  for cnd in ev.conditions[:]:
#    if isinstance(cnd, IsDone) and cnd.values == {"kylie_investigation_2"}:
#      ev.conditions.remove(cnd)
#    elif isinstance(cnd, PersonTarget) and cnd.id == "kylie":
#      ev.conditions.remove(cnd)
# Attachments 00_camilamod.rpy 352 bytes Views: 0 Last edited: Nov 9, 2024 Expand Signature
# Love & Sex Second Base mods: Unlock NewGame+ & Gallery | Bree Gamer & Maid paths | Camila without Kylie Reactions: mams3425, Tiffa Adill, Robin_Scales and 2 others
