label gallery_anonymous50000_setup_hero:
    $ heroname = Anonymous50000_var.gallery_anonymous50000_chars["hero"]["first_name"]
    $ anon_family_name = Anonymous50000_var.gallery_anonymous50000_chars["hero"]["last_name"]
    $ birth_day = randint(1, 31)
    $ birth_month = randchoice(SEASONS)
    if Anonymous50000_var.gallery_anonymous50000_chars["hero"]["sex_hero"]:
        $ anon_sex_hero = "male"
        $ heroname = "Mike"
    else:
        $ anon_sex_hero = "female"
        $ heroname = "Bree"

    $ hero.initialize( heroname, anon_family_name, anon_sex_hero, str(5000), str(14), birth_month, True)
    $ hero.charm = Anonymous50000_var.gallery_anonymous50000_chars["hero"]["charm"]
    $ hero.fitness = Anonymous50000_var.gallery_anonymous50000_chars["hero"]["fitness"]
    $ hero.energy = 7
    $ hero.flags.sexperience = Anonymous50000_var.gallery_anonymous50000_chars["hero"]["flags.sexperience"]
    $ GALLERY_MODE = Anonymous50000_var.gallery_anonymous50000_chars["hero"]["condom"]
    $ dup31d = Event._registry
    if not dup31d.get("TestMe"):
        $ do_event = Event("TestMe")
    python:
        for item in Item.all():
            if discard_mode and item.one_only:
                continue
            hero.gain_item(item.name)
    # Old Code #TODO
    # $ hero.initialize(Anonymous50000_var.gallery_anonymous50000_chars["hero"]["first.name"], Anonymous50000_var.gallery_anonymous50000_chars["hero"]["last.name"], 500, 1, 1, 1999)
    # $ hero.inventory["dildo"] = Item("dildo")    # $ hero.inventory["anal beads"] = Item("anal beads")
    # $ hero.inventory["bondage ropes"] = Item("bondage ropes")
    # $ hero.inventory["luxury bed"] = Item("luxury bed")
    # $ hero.inventory["blindfold"] = Item("blindfold")
    # $ hero.inventory["drugs"] = Item("drugs")
    # $ hero.inventory["baseball bat"] = Item("baseball bat")
    # $ hero.gain_skill("shibari")    # $ hero.gain_skill("massage")
    # $ hero.gain_skill("martial_arts")
    # $ hero.gain_skill("shooting")    # $ hero.gain_skill("work")
        for skill_id in YAML_SKILLS:
            hero.gain_skill(skill_id)
        for person in Person.all():
            person.love.max = 200
            person.sub.max = 100
            person.love = 200
            person.sub = 100
            for attr in person.get_attributes():
                attr.val = attr.max
    $ kylie.yandere.max = 90
    $ minami.siscon.max = 100
    $ reona.purity.max = 20
    $ kylie.yandere = 90
    $ minami.siscon = 100
    $ reona.purity = 20
    return
