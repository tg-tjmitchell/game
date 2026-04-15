init python:
#   the mod will add another button to the "porch" through which one can buy a skill book
    Consumable("skill_book_foodie", display_name="Skill book: foodie", price=200, label="foodie_skill_book", uses=10, tooltip="A book to learn how to be a gourmand", conditions=[HeroTarget(MinStat("energy", 2), MinStat("hunger", 2), MinStat("grooming", 2), MinStat("fun", 2))], one_only=True)
#   posts/17619826 Shay Cormac
    Activity(**{
        "name": "place_book_order",
        "label": "place_book_order",
        "display_name": "Order a book",
        "rooms": "house",
        "conditions": [
            IsHour(8, 21),
            HeroTarget(
                MinStat("money", 200),
                Not(InInventory("skill_book_foodie")),
                Not(HasSkill("foodie")),
                MinStat("energy", 0),
                MinStat("hunger", 0),
                MinStat("grooming", 0),
                MinStat("fun", 0),
                ),
            ],
        "icon": "shop",
        "do_once": False,
        "once_day": False,
        "duration": 0,
        "order": 1,
        })

label place_book_order:
    $ hero.gain_item("skill_book_foodie")
    $ hero.money -= 200
    return

label foodie_skill_book:
    if hero.has_skill("foodie"):
        "I know everything I need to about food."
    else:
        if hero.has_skill("bookworm"):
            $ game.pass_time(1, True)
        else:
            $ game.pass_time(2, True)
        $ hero.gain_skill("foodie", 10)
        $ skill = hero.skills.foodie.value
        "I read about different foods. ([skill]%%)"
    return # posts/17619826
#Shay Cormac -> Jul 24, 2025 -> #43,261  
#DarkWalker13 said: Yoo perfect, I was just looking on net on how to deal with Kylie, wanted to unlock Camilla but felt wrong trying to Yandere path instead reform path just for that.
# So this will allow me to go down Yandere park, unlock camilla, get her out of jail and put her back on reform parth or wont be possible? 
#I double-checked, and to the best of my knowledge the "toggle" puts Kylie back on the street in the same shape that she was before getting arrested. So from that side of things, yes, it should be possible.
# However, off the top of my head, if you go down the "yandere" path then the "reform" path can get locked if the wrong choices are made (due to flags set).
# The good news is that you can do it backwards, go down the "reform" path first, then "yandere".
# In fact (trying to avoid spoilers here), if you do not do the "reform" path then you can accidentally get to a game over.
# (If "yandere" points go too high, which the "reform" path will lock fromhappening, yet leave just enough room to trigger all the "safe" yandereevents, up to the prison and Camila)
# On yet another subject...     I've roughed up another teeny "soft mod", but this one is a bit more questionable.
# The tl;dr is the mod will add another button to the "porch" through which one can buy a skill book (same as all the other skill books from the Book Store) that will allow the acquisition of the "foodie" skill (which normally can only be acquired during the intro, at the cost of other options).
#Spoiler: Why?    During Amy's path, and her integration into the Band harem, there is one event with Kleio that (in my opinion) has "excessively" high requirements.
# Technically you do not need this sub-event in order to integrate Amy into the band, but you will miss out on a Kleio/Amy threesome, which maybe an insignificant, short event, but still.
# Normally one needs to have both "shooting" and "foodie" skill in order to pass this event properly and get the threesome, however that means forcing very specific choices during the intro (and sacrificing other options) or having to replay the game a second time, none of which is ideal.
# I've read though all of the requirements for all of the events in the game and this is the only one with this issue.
# In other events you don't miss out on anything and there are always options.  #### Okay, but why not add a book for "shooting" as well (or instead)?
# Put simply, I like to keep the game as vanilla as possible, and the "foodie" skill is almost as useless as "golf", so there's virtually no harm in adding it this way, while the "shooting" skill actually playsa more substantial role in Aletta's path, and thus adding it this way feels ever so slightly more "cheaty" than this.
#Attachments -> _00_foodie_skill.rpy 1.5 KB
label gallery_anonymous50000_test_clothes_for_char:
#    $ OUTFITS = ['apron', 'bikini', 'bowsette', 'casual', 'casual2', 'christmas', 'cosplay', 'cowkini', 'crossdress', 'daddy', 'date',
#               'halloween', 'jail', 'lpswimsuit', 'maid', 'naked', 'nun', 'pinkmaid', 'rope', 'rpg', 'santa', 'sexycasual', 'sexydate',
#               'sexyswimsuit', 'sexyunderwear', 'sexywork', 'sleep', 'sluttydate', 'sluttyswimsuit', 'sport', 'strapon', 'stripper', 'suit',
#               'swimsuit', 'swimsuitb', 'towel', 'underwear', 'wedding', 'work']

    $ gallery_anonymous50000_init_chars()
    $ orig_custom_clothes = Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_test_selected_char]["custom_clothes"]
    $ orig_clothe = Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_test_selected_char]["clothes"]
    $ i = 0
    $ aborted = False
    $ orig_possible = Anonymous50000_var.data["characters"][Anonymous50000_var.gallery_anonymous50000_test_selected_char]["variables"]["special"]["clothes"]["possible"]
    $ Anonymous50000_var.data["characters"][Anonymous50000_var.gallery_anonymous50000_test_selected_char]["variables"]["special"]["clothes"]["possible"] = []

    $ nCurrentLayout = Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds[int(whichBackground)]
    $ renpy.scene()
    $ renpy.show("262Bkgrd")

    while i < len(OUTFITS):
        $ Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_test_selected_char]["custom_clothes"] = True
        $ Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_test_selected_char]["clothes"] = OUTFITS[i]
        $ renpy.call("gallery_anonymous50000_setup")
        $ rretre = OUTFITS[i] # $ renpy.scene()
    #    $ renpy.show(Anonymous50000_var.gallery_anonymous50000_test_selected_char)
        $ renpy.show(f"{Anonymous50000_var.gallery_anonymous50000_test_selected_char} {rretre}")
        $ renpy.say(None, Anonymous50000_var.gallery_anonymous50000_test_selected_char + " " + OUTFITS[i])
        $ renpy.call("gallery_anonymous50000_end_replay")

        menu:
            "Valid":
                $ Anonymous50000_var.data["characters"][Anonymous50000_var.gallery_anonymous50000_test_selected_char]["variables"]["special"]["clothes"]["possible"].append(OUTFITS[i])
                $ i = i + 1
            "No" if Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_test_selected_char]["clothes"] != "naked":
                $ i = i + 1
            "Rollback":
                $ i = i - 1
                python:
                    if OUTFITS[i] in Anonymous50000_var.data["characters"][Anonymous50000_var.gallery_anonymous50000_test_selected_char]["variables"]["special"]["clothes"]["possible"]:
                        Anonymous50000_var.data["characters"][Anonymous50000_var.gallery_anonymous50000_test_selected_char]["variables"]["special"]["clothes"]["possible"].remove(OUTFITS[i])
            "Abort":
                $ i = len(OUTFITS)
                $ aborted = True

    $ Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_test_selected_char]["custom_clothes"] = orig_custom_clothes
    $ Anonymous50000_var.gallery_anonymous50000_chars[Anonymous50000_var.gallery_anonymous50000_test_selected_char]["clothes"] = orig_clothe
    if aborted:
        $ Anonymous50000_var.data["characters"][Anonymous50000_var.gallery_anonymous50000_test_selected_char]["variables"]["special"]["clothes"]["possible"] = orig_possible
    $ Anonymous50000_file_facade.saveJSON()
    call screen gallery_anonymous50000_test
    return
