init 1001 python:
    class Anonymous50000_slider(Anonymous50000_variable):
        def __init__(self, variable, variable_name, value, min, max, custom_action=None):
            super(Anonymous50000_slider, self).__init__(variable, variable_name, value, custom_action)
            self._min = min
            self._max = max

        @property
        def min(self):
            return self._min

        @property
        def max(self):
            return self._max

        @property
        def range(self):
            return self._max - self._min

        @property
        def value(self):
            return self._value - self._min

        @value.setter
        def value(self, value):
            self.setValue(value)

        def setValue(self, value):
            self._value = value + self._min
            # for key in self._variable.keys():
            #    self._variable[key] = self._value

            if self._custom_action:
                self._custom_action(self)
            renpy.restart_interaction()

        def toString(self):
            return self.name + " = " + str(self._value)

        def isSlider(self):
            return True
