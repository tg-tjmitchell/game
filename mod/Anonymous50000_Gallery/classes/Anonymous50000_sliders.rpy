init 1001 python:
    class Anonymous50000_sliders(Anonymous50000_variable):

        def __init__(self, variable, variable_name, value, min, max, same_as=None, custom_action=None):
            super(Anonymous50000_sliders, self).__init__(variable, variable_name, value, same_as, custom_action)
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
        
        def toString(self):
            return self.name + " = " + str(self.value)
        
        def isSlider(self):
            return True
