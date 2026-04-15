init 1000 python:
    import re

    original_say = renpy.say

    class Anonymous50000_Text_Replacer():
        replacers = []

        def __init__(self, whoBase=None, newWho=None, whatBase=None, newWhat=None):
            self.whoBase = whoBase
            self.newWho = newWho
            self.whatBase = whatBase
            self.newWhat = newWhat

        def who_replacer(whoBase, newWho):
            self.whoBase = whoBase
            self.newWho = newWho

        def replace_who(self, who):
            if who:
                if(self.whoBase is None):
                    return who

                if(isinstance(who, str)):
                    name = who
                else:
                    name = who.name

                if(self.whoBase not in name):
                    return who


                return self.newWho
            return who

        def say_replacer(whatBase, newWhat):
            self.whatBase = whatBase
            self.newWhat = newWhat

        def replace_what(self, what):
            if(self.whatBase is None):
                return what

            return what.replace(self.whatBase, self.newWhat)

        @classmethod
        def createWhoReplacer(cls, who, newWho):
            instance = cls(whoBase=who, newWho=newWho)
            Anonymous50000_Text_Replacer.replacers.append(instance)
            return instance

        @classmethod
        def createWhatReplacer(cls, what, newWhat):
            instance = cls(whatBase=what, newWhat=newWhat)
            Anonymous50000_Text_Replacer.replacers.append(instance)
            return instance


        @staticmethod
        def pre_and_post_say(who, what, *args, **kwargs):
            global original_say

            (who, what, args, kwargs) = Anonymous50000_Text_Replacer.prefix_say(who, what, *args, **kwargs)

            original_say(who, what, *args, **kwargs)

            Anonymous50000_Text_Replacer.postfix_say(who, what, *args, **kwargs)

        @staticmethod
        def prefix_say(who, what, *args, **kwargs):
            for replace in Anonymous50000_Text_Replacer.replacers:
                who = replace.replace_who(who)
                what = replace.replace_what(what)

            return (who, what, args, kwargs)

        @staticmethod
        def postfix_say(who, what, *args, **kwargs):
            return (who, what, args, kwargs)

    def patched_say(who, what, *args, **kwargs):
        Anonymous50000_Text_Replacer.pre_and_post_say(who, what, *args, **kwargs)
    # renpy.say = patched_say
    # Anonymous50000_Text_Replacer.createWhoReplacer("bree", "OMG")
    # Anonymous50000_Text_Replacer.createWhatReplacer("get", "come in")
