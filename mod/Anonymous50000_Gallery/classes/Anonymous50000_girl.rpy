init 1002 python:
    class Anonymous50000_girl(Anonymous50000_character):
        def __init__(self, character_name):
            # character = Anonymous50000_var.getGirls()[character_name.lower()]
            self.love = Anonymous50000_slider(variable="test", variable_name="Love", value=200, min=0, max=200)
            self.sub = Anonymous50000_slider(variable="test", variable_name="Submission", value=200, min=-200, max=200)
            self.number_of_sex = Anonymous50000_slider(variable="test", variable_name="NumberOfSex", value=10, min=0, max=50)
            self.number_of_anal = Anonymous50000_slider(variable="test", variable_name="NumberOfAnal", value=10, min=0, max=50)
            self.sexperience = Anonymous50000_slider(variable="test", variable_name="Sexperience", value=100, min=0, max=100)
            self.status = Anonymous50000_choice(variable="test", variable_name="Status", value="just friend", choices=["just friend", "girlfriend", "sex slave"])
            self.custom_clothes = Anonymous50000_choice(variable="test", variable_name="Clothes", value="sexyswimsuit", choices=["casual", "sexyswimsuit", "naked"], custom_action="change_clothes")
            # Anonymous50000_output.debugPrint(self)
            variables = [
                self.love,
                self.sub,
                self.number_of_sex,
                self.number_of_anal,
                self.sexperience,
                self.status,
                self.custom_clothes,
            ]

            super(Anonymous50000_girl, self).__init__(character_name, variables)
