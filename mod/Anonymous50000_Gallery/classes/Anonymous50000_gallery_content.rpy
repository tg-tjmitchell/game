init 999 python:
    class Anonymous50000_gallery_content:
        def __init__(self, _label, _name, _char, _category, _thumbnail, _description):
            self.label = _label
            self.name = _name
            self.char = _char
            self.category = _category
            self.thumbnail = _thumbnail
            self.description = _description

        def play(self):
            Replay(self.label)

        def getLabel(self):
            return self.label

        def getName(self):
            return self.name

        def getChar(self):
            return self.char

        def getCategory(self):
            return self.category

        def getThumbnail(self):
            return self.thumbnail

        def getDescription(self):
            return self.description

