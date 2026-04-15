init 1000 python:
    def addAllSceneToPersistent():
        import re

        Anonymous50000_output.infoPrint("starting to add gallery_files")

        for file in renpy.list_files():
            if re.match("mod/Anonymous50000_Gallery/gallery_files/.*.rpy$", file):
                f = renpy.file(file)
                lines = f.readlines()
                # Anonymous50000_output.infoPrint("loaded file " + file)

                #TODO temp Fix
                #Warn Don't forgot
                for i in range(len(lines)):
                    lines[i] = lines[i].decode('utf-8').replace("\r\n", "\n")

                # Anonymous50000_output.infoPrint("loaded file " + file)

                name = lines[0].split(" : ")[1]
                #name = name.strip()
                name = name[:len(name)-1]
                char = lines[1].split(" : ")[1].split(", ")
                #char = char.strip()
                char[len(char)-1] = char[len(char)-1][:len(char[len(char)-1])-1]

                category = lines[2].split(" : ")
                if(len(category)>1):
                    category = category[1].strip()
                    if(len(category)>1):
                        category = category
                    else:
                        category = "uncategorized"
                else:
                    category = "uncategorized"
                thumbnail = lines[3].split(" : ")[1]
                #thumbnail = thumbnail.strip()
                if(len(thumbnail)>1):
                    thumbnail = thumbnail[:len(thumbnail)-1]
                else:
                    thumbnail = default_thumbnail
                description = lines[4].split(" : ")[1]
                #description = description.strip()
                if(len(description)>1):
                    description = description[:len(description)-1]
                else:
                    description = ""

                label = lines[6].split(" ")[1]
                label = label[:len(label)-1]
                label = label[:len(label)-1]
                if(label[len(label)-1] == ")"):
                    x = len(label)-1
                    while(label[x]!="("):
                        x-=1
                    label = label[:x]
                scene = Anonymous50000_gallery_content(label, name, char, category, thumbnail, description)

                addSceneToPersistent(scene)

            if re.match("mod/Anonymous50000_Gallery/gallery.mod$", file):
                # open the file used 
                f = renpy.file(file)
                # read the content of the file opened 
                lines = f.readlines()
                Anonymous50000_output.infoPrint("loaded monolithic file")
                for i in range(len(lines)):
                    lines[i] = lines[i].decode('utf-8').replace("\r\n", "\n")

                for i in range(len(lines)):
                    # read 10th line start from 0
                    # print(lines[9]) 
                    # print first 3 lines
                    # print(lines[0:3])
                    matches = re.findall(r'name ', lines[i])
                    if matches:
                        # Anonymous50000_output.infoPrint(lines[i])
                        name = lines[i].split(" : ")[1]
                        name = name[:len(name)-1]
                        # Anonymous50000_output.infoPrint(name)

                        charline = i+1
                        char = lines[charline].split(" : ")[1].split(", ")
                        char[len(char)-1] = char[len(char)-1][:len(char[len(char)-1])-1]
                        # Anonymous50000_output.infoPrint(char)

                        catline = i+2
                        category = lines[catline].split(" : ")
                        if(len(category)>1):
                            category = category[1].strip()
                            if(len(category)>1):
                                category = category
                            else:
                                category = "uncategorized"
                        else:
                            category = "uncategorized"
                        # Anonymous50000_output.infoPrint(category)
                        # thumbnail = lines[3].split(" : ")[1]
                        # if(len(thumbnail)>1):
                        #    thumbnail = thumbnail[:len(thumbnail)-1]
                        # else:
                        #    thumbnail = default_thumbnail
                        thumbnail = ""

                        descrline = i+4
                        description = lines[descrline].split(" : ")[1]
                        description = description[:len(description)-1]
                        # Anonymous50000_output.infoPrint(description)

                        labeline = i+5
                        label = lines[labeline].split(" ")[1]
                        label = label[:len(label)-1]
                        label = label[:len(label)-1]
                        if(label[len(label)-1] == ")"):
                            x = len(label)-1
                            while(label[x]!="("):
                                x-=1
                            label = label[:x]
                        # Anonymous50000_output.infoPrint(label)
                        scene = Anonymous50000_gallery_content(label, name, char, category, thumbnail, description)
                        # Anonymous50000_output.infoPrint(scene)
                        addSceneToPersistent(scene)

        Anonymous50000_output.infoPrint("ended adding gallery files")

    def addCategoryInPersistentIfNotExist(category):
        if not (category in Anonymous50000_var.gallery_anonymous50000_categories):
            Anonymous50000_var.gallery_anonymous50000_categories.append(category)

    def addCharEmptyListInPersistentIfNotExist(char):
        if not (char in Anonymous50000_var.gallery_anonymous50000_label):
            lists = []
            Anonymous50000_var.gallery_anonymous50000_label[char] = lists

    def addSceneToPersistent(scene):
        addCategoryInPersistentIfNotExist(scene.getCategory())

        for char in scene.getChar():
            # Anonymous50000_output.debugPrint(char)
            addCharEmptyListInPersistentIfNotExist(char)
            Anonymous50000_var.gallery_anonymous50000_label[char].append(scene)
