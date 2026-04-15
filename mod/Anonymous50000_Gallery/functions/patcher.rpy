init 1000 python:
    def gallery_anonymous50000_patch_functions():
        if len(Anonymous50000_var.gallery_anonymous50000_backup_functions.keys())==0:
            # ToDo fix
            # Anonymous50000_var.gallery_anonymous50000_backup_functions["Harem.find"] = Harem.find
            # Harem.find = gallery_anonymous50000_harem_find

            #Patch Clothes
            for char in Anonymous50000_var.gallery_anonymous50000_chars.keys():
                if char in ["game", "hero", "mod"]:
                    pass
                elif(Anonymous50000_var.gallery_anonymous50000_chars[char]["custom_clothes"]):
                    clothes = Anonymous50000_var.gallery_anonymous50000_chars[char]["clothes"]
                    exec('Anonymous50000_var.gallery_anonymous50000_backup_functions[str(char) + ".get_clothes"] = ' + str(char) + '.get_clothes')
                    exec(str(char) + ".get_clothes = lambda : \"" + clothes + "\"")
                    exec('Anonymous50000_var.gallery_anonymous50000_backup_functions[str(char) + ".set_gone_forever"] = ' + str(char) + '.set_gone_forever')
                    exec(str(char) + ".set_gone_forever = lambda : None")

            #Patch get_harems
            for char in Anonymous50000_var.gallery_anonymous50000_chars.keys():
                if char in ["game", "hero", "mod"]:
                    pass
                else:
                    exec('Anonymous50000_var.gallery_anonymous50000_backup_functions[str(char) + ".get_harems"] = ' + str(char) + '.get_harems')
                    exec(str(char) + '.get_harems = lambda : ["' + str(char) + '"]')

            #Patch game function
            #Anonymous50000_var.gallery_anonymous50000_backup_functions["game.pass_time"] = game.pass_time
            #game.pass_time = lambda x : x

    @staticmethod
    def gallery_anonymous50000_harem_find(person, name=None, is_active=True):
        return ["ayesha", "bree", "cassidy", "emma", "kylie", "sasha", "minami", "samantha", "lexi"]
# Aletta, Alexis, Amy, Angela, Anna, Audrey, Ayesha, Bree, Camila, Cassidy, Cherie, Danny, Dwayne, Emma, Hanna, Harmony, Jack, Kat, Kleio, Kylie, Lavish, Lexi, Master, Mike, Minami, Morgan, Palla, Reona, Ryan, Samantha, Sasha, Scottie, Shawn, Shiori, Victor
# Harems: home, band, bitchy, college, criminal, electronic, fashion, friendly, gaming, goth, jail, jealous, metal, office, pixie, sporty, taming, taphophile
