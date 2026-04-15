init 1000 python:
    class Anonymous50000_variable:

        def __init__(self, variable, variable_name, value, custom_action=None):
            self._variable = variable
            self._name = variable_name
            self._value = value
            self._custom_action = custom_action

            self._variable = self._value

        @property
        def value(self):
            return self._value
        
        @value.setter
        def value(self, value):
            self.setValue(value)

        @property
        def name(self):
            return self._name

        def setValue(self, value):
            self._value = value
            # Anonymous50000_output.debugPrint(self)
            # Anonymous50000_output.debugPrint(value)
            # for key in self._variable.keys():
            #     self._variable[key] = self._value
            if self._custom_action=="change_clothes":
                self.change_clothes()
        
        def toString(self):
            return self._value

        def isSlider(self):
            return False

        def isChoice(self):
            return False

        def change_clothes(self):
            renpy.show_screen("gallery_anonymous50000_current_character_apparence", clothes=self.value)
