init 1000 python:
    def gallery_anonymous50000_addFile(fileName):
        import os
        import re
        chrnm = fileName.split('_')
        flNm = fileName
        for letter in flNm:
            if letter == '_':
                flNm = flNm.replace(letter, ' ')
        chrnmp = ' ' # The upper() method returns the string in upper case
        catp = ' '   # The lower() method returns the string in lower case
        for chrnml in chrnm:
            if chrnml == "aletta":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "alexis":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "amy":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "angela":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "anna":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "audrey":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "ayesha":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "bree":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "camila":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "cassidy":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "cherie":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "danny":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "dwayne":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "emma":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "hanna":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "harmony":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "jack":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "kat":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "kleio":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "kylie":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "lavish":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "lexi":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "kiara":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "natalie":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "master":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "mike":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "minami":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "morgan":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "palla":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "reona":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "ryan":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "samantha":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "sasha":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "scottie":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "shawn":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "shiori":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "victor":
                chrnmp = chrnmp + ", " + chrnml
            elif chrnml == "threesome":
                catp = " H-Scene"
                chrnmp = chrnmp + ", harems"
                break
            elif chrnml == "harem":
                # catp = " harems" not used
                chrnmp = chrnmp + ", harems"
            elif chrnml == "texts":
                catp = " Dirty Talk"
                break
            elif chrnml == "event":
                catp = " Dirty Talk, H-Scene"
                break
            elif chrnml == "pet":
                catp = " Dirty Talk"
                break
            elif chrnml == "talk":
                catp = " Dirty Talk"
                break
            elif chrnml == "beats":
                catp = " Dirty Talk"
                break
            elif chrnml == "chat":
                catp = " Dirty Talk"
                break
            elif chrnml == "propose":
                catp = " SFW"
                break
            elif chrnml == "go":
                catp = " SFW"
                break
            elif chrnml == "ask":
                catp = " SFW"
                break
            elif chrnml == "greet":
                catp = " SFW"
                break
            elif chrnml == "gift":
                catp = " SFW"
                break
            elif chrnml == "date":
                catp = " SFW"
                break
            elif chrnml == "love":
                catp = " H-Scene"
                break
            elif chrnml == "condom":
                catp = " H-Scene"
                break
            elif chrnml == "dance":
                catp = " H-Scene"
                break
            elif chrnml == "halloween":
                catp = " halloween"
                break
            elif chrnml == "kink":
                catp = " H-Scene"
                break
            elif chrnml == "sex":
                catp = " H-Scene"
                break
            elif chrnml == "slap":
                catp = " H-Scene"
                break
            elif chrnml == "kiss":
                catp = " H-Scene"
                break
            elif chrnml == "massage":
                catp = " H-Scene"
                break
            elif chrnml == "ass":
                catp = " H-Scene"
                break
            elif chrnml == "reaction":
                catp = " Dirty Talk"
                break
            elif chrnml == "desire":
                catp = " Dirty Talk"
                break
            elif chrnml == "give":
                catp = " SFW"
                break
            elif chrnml == "offer":
                catp = " SFW"
                break
            elif chrnml == "ending":
                catp = " Ending"
                break
            elif chrnml == "fuck":
                catp = " H-Scene"
                break
            elif chrnml == "hottub":
                catp = " H-Scene"
                break
        filename0 = config.basedir + '/game/mod/Anonymous50000_Gallery/gallery_files/' + fileName + '.rpy'
        os.makedirs(os.path.dirname(filename0), exist_ok=True)
        f = open(config.basedir + '/game/mod/Anonymous50000_Gallery/gallery_files/' + fileName + '.rpy', 'w+')
        f.writelines([
        '#name : ' + flNm + '\n',
        '#char :' + chrnmp + '\n',
        '#category :' + catp + '\n',
        '#thumbnail : TODO' + '\n',
        '#description : TODO' + '\n',
        '' + '\n',
        'label gallery_anonymous50000_' + fileName + ':' + '\n',
        '   call gallery_anonymous50000_setup' + '\n',
        '   call ' + fileName + '\n',
        '' + '\n',
        '   call gallery_anonymous50000_end_replay' + '\n',
        '   $renpy.end_replay()' + '\n',
        '   return'
        ])
        f.close()
