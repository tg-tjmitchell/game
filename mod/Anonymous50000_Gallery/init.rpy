init 1005 python:
    def saveBackgroundSelection(path): # config.use_cpickle = False
        Anonymous50000_var.data["background_path"] = path

    def saveSelectedChar(char_name):
        Anonymous50000_var.data["selected_char"] = char_name

    def sort_gal_item_by_categories(gal_item):
        return gal_item.category

    def sort_gal_item_by_name(gal_item):
        return gal_item.name

    def gallery_anonymous50000_init_chars():
        gallery_anonymous50000_init_char_settings()

    # import cPickle as pickle
    # if persistent.anonymous50000_characters is None:
    #    persistent.anonymous50000_characters = pickle.dumps(Anonymous50000_characters())
    # if anonymous50000_characters is None:
    #    anonymous50000_characters = pickle.loads(persistent.anonymous50000_characters)
    # def get_save_check_point_id():
    #    while True:
    #        i = renpy.random.randint(0, 100000)
    #        if not renpy.can_load("checkpoint_"+str(i)):
    #            break
    #    return "checkpoint_"+str(i)
    # Test pickling
    # test = Anonymous50000_characters()
    # with open(config.basedir.replace("\\", "/") + "/" + "characters.pickle", "w") as f:
    #    pickle.dump(test, f, protocol=pickle.HIGHEST_PROTOCOL)
    # with open(config.basedir.replace("\\", "/") + "/" + "characters.pickle", "r") as f:
    #    pickle.load(f)

    config.label_overrides = {
    "hour_selection" : "hour_selection_dump",
    "tomorrow_selection" : "tomorrow_selection_dump",
    "tickle" : "tickle_dump",
    "end_of_week_selection" : "end_of_week_selection_dump",
    "select_date_time" : "select_date_time_dump",
    "npc_bye_outfit" : "npc_bye_outfit_dump",
    "check_condom_usage" : "check_condom_usage_dump",
    "sleep" : "sleep_dump",
    "haircut" : "haircut_dump",
    "reona_event_04" : "reona_event_04_dump",
    "reona_event_04b" : "reona_event_04b_dump",
    "reona_event_05" : "reona_event_05_dump",
    "emma_event_09_do_what" : "emma_event_09_do_what_mod",
    "samantha_fuck_date_doggy" : "samantha_fuck_date_doggy_mod",
    "heart_attack" : "heart_attack_mod"
    }

    # addBackgroundToPersistent()
    addAllSceneToPersistent()

    Anonymous50000_var.gallery_anonymous50000_label_key_sort = []
    for keyname in Anonymous50000_var.gallery_anonymous50000_label:
        Anonymous50000_var.gallery_anonymous50000_label_key_sort.append(keyname)
    Anonymous50000_var.gallery_anonymous50000_label_key_sort.sort()

    Anonymous50000_var.gallery_anonymous50000_categories.sort()

    Anonymous50000_file_facade.loadSettingsToPersistent()

    Anonymous50000_var.gallery_anonymous50000_background = Anonymous50000_var.data["background_path"]
    Anonymous50000_var.gallery_anonymous50000_selected_char = Anonymous50000_var.data["selected_char"]

    gallery_anonymous50000_init_chars()
