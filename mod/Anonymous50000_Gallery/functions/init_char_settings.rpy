init 1000 python:
    def gallery_anonymous50000_init_char_settings():
        if not (Anonymous50000_var.gallery_anonymous50000_selected_char in Anonymous50000_var.gallery_anonymous50000_chars):

            for char in Anonymous50000_var.data["characters"].keys():
                Anonymous50000_var.gallery_anonymous50000_chars[char] = {}
                variables = Anonymous50000_var.data["characters"][char]["variables"]

                for variable in variables.keys():
                    for var in variables[variable].keys():
                        type_of_var = variables[variable][var]["type"]
                        name = var
                        display = variables[variable][var]["name"]
                        same_as = variables[variable][var]["same as"]
                        current_value = variables[variable][var]["value"]
                        if(type_of_var=="int"):
                            current_value = int(current_value)
                        elif(type_of_var=="string"):
                            pass
                        elif(type_of_var=="boolean"):
                            current_value = current_value == "True"

                        Anonymous50000_var.gallery_anonymous50000_chars[char][name] = current_value
                        for var_name in same_as:
                            Anonymous50000_var.gallery_anonymous50000_chars[char][var_name] = current_value
