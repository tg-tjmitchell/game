init 999 python:
    class Anonymous50000_gallery_player:
        @staticmethod
        def prepareReplayValue():
            gallery_anonymous50000_patch_functions()
            dup312d = Event._registry
            if not dup312d.get("Patch"):
                do_event = Event("Patch")

            for char in Anonymous50000_var.gallery_anonymous50000_chars.keys():
                if(char in ["hero", "game", "mod"]):
                    pass
                else:
                    for var in Anonymous50000_var.gallery_anonymous50000_chars[char].keys():
                        if var == "clothes":
                            pass
                        elif var == "custom_clothes":
                            pass
                        elif var == "is_pregnant":
                            if Anonymous50000_var.gallery_anonymous50000_chars[char][var]:
                                Anonymous50000_var.getGirls()[char].counters.pregnant = 9
                            else:
                                Anonymous50000_var.getGirls()[char].counters.pregnant = 0
                        else:
                            if (type(Anonymous50000_var.gallery_anonymous50000_chars[char][var]) is str):
                                string = str(char) + "." + str(var) + "=\"" + str(Anonymous50000_var.gallery_anonymous50000_chars[char][var] + "\"")
                                exec(string)
                            else:
                                if (len(var)>8 and var[:8]=="set_flag"):
                                    string = str(char) + "." + var[:len(var)-1] + ", " + str(Anonymous50000_var.gallery_anonymous50000_chars[char][var]) + ")"
                                    exec(string)
                                else:
                                    string = str(char) + "." + str(var) + "=" + str(Anonymous50000_var.gallery_anonymous50000_chars[char][var])
                                    exec(string)
                                    for cat in Anonymous50000_var.data["characters"][char]["variables"].keys():
                                        if var in Anonymous50000_var.data["characters"][char]["variables"][cat].keys():
                                            for sameas in Anonymous50000_var.data["characters"][char]["variables"][cat][var]["same as"]:
                                                string = str(char) + "." + str(sameas) + "=" + str(Anonymous50000_var.gallery_anonymous50000_chars[char][var])
                                                exec(string)

        @staticmethod    
        def endReplayValue():
            gallery_anonymous50000_revert_patch_functions()
