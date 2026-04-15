init 1000 python:
    def addBackgroundToPersistent():
        addBackgroundToList(Anonymous50000_var.gallery_anonymous50000_sorted_backgrounds)

    def addBackgroundToList(list):
        import re

        files = renpy.list_files()
        for file in files:
            if (file[len(file)-4:] == "webp"):
                if re.match(".*bg/.*", file):
                    list.append(file)
        list.sort()
