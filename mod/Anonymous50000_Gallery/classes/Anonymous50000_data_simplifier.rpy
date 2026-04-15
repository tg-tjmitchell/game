init 999 python:
    class Anonymous50000_data_simplifier:
        dict_of_simplified_dict = {}

        @staticmethod
        def getData():
            return Anonymous50000_var.data

        @staticmethod
        def getDataKey():
            return Anonymous50000_data_simplifier.getData().keys()

        @staticmethod
        def getDataOfChar(char):
            return Anonymous50000_data_simplifier.getData()["characters"][char]

        @staticmethod
        def getDataOfPersistentSelectedChar():
            return Anonymous50000_data_simplifier.getDataOfChar(Anonymous50000_var.gallery_anonymous50000_selected_char)

        @staticmethod
        def getAllVarOfChar(char):
            if not char in Anonymous50000_data_simplifier.dict_of_simplified_dict:
                simplified_dict = {}
                for subcategory in Anonymous50000_data_simplifier.getDataSubcategoryKeysOfChar(char):
                    for var in Anonymous50000_data_simplifier.getDataOfCharWithSubcategoryKeys(char, subcategory):
                        simplified_dict[var] = Anonymous50000_data_simplifier.getDataCharVarWithSubcategory(char, subcategory, var)
                Anonymous50000_data_simplifier.dict_of_simplified_dict[char] = simplified_dict
            return Anonymous50000_data_simplifier.dict_of_simplified_dict[char]

        @staticmethod
        def getAllVarOfCurChar():
            return Anonymous50000_data_simplifier.getAllVarOfChar(Anonymous50000_var.gallery_anonymous50000_selected_char)

        @staticmethod
        def getDataKeyOfChar(char):
            return Anonymous50000_data_simplifier.getDataOfChar(char).keys()

        @staticmethod
        def getDataSubcategoryKeysOfChar(char):
            return Anonymous50000_data_simplifier.getDataOfChar(char)["variables"].keys()

        @staticmethod
        def getDataOfCharWithSubcategory(char, subcategory):
            return Anonymous50000_data_simplifier.getDataOfChar(char)["variables"][subcategory]

        @staticmethod
        def getDataOfCharWithSubcategoryKeys(char, subcategory):
            return Anonymous50000_data_simplifier.getDataOfCharWithSubcategory(char, subcategory).keys()

        @staticmethod
        def getDataCharVarWithSubcategory(char, subcategory, var):
            return Anonymous50000_data_simplifier.getDataOfCharWithSubcategory(char, subcategory)[var]

        @staticmethod
        def getBarValueOf(char, var):
            simplified_dict = Anonymous50000_data_simplifier.getAllVarOfChar(char)
            return Anonymous50000_var.gallery_anonymous50000_chars[char][var]-int(simplified_dict[var]["range_min"])

        @staticmethod
        def getBarValueOfCurChar(var):
            return Anonymous50000_data_simplifier.getBarValueOf(Anonymous50000_var.gallery_anonymous50000_selected_char, var)
        
        @staticmethod
        def getRangeBarValueOf(char, var):
            simplified_dict = Anonymous50000_data_simplifier.getAllVarOfChar(char)
            return int(simplified_dict[var]["range_max"])-int(simplified_dict[var]["range_min"])

        @staticmethod
        def getRangeBarValueOfCurChar(var):
            return Anonymous50000_data_simplifier.getRangeBarValueOf(Anonymous50000_var.gallery_anonymous50000_selected_char, var)

        @staticmethod
        def setValueOfChar(char, var, value):
            simplified_dict = Anonymous50000_data_simplifier.getAllVarOfChar(char)
            for subcategory in Anonymous50000_var.data["characters"][char]["variables"].keys():
                if var in Anonymous50000_var.data["characters"][char]["variables"][subcategory].keys():
                    if simplified_dict[var]["type"] == "int":
                        value = int(value)+int(Anonymous50000_var.data["characters"][char]["variables"][subcategory][var]["range_min"])
                    elif simplified_dict[var]["type"] == "string":
                        pass
                    elif simplified_dict[var]["type"] == "boolean":
                        value = bool(value)
                    Anonymous50000_var.data["characters"][char]["variables"][subcategory][var]["value"] = str(value)
                    Anonymous50000_var.gallery_anonymous50000_chars[char][var] = value
                    break

        @staticmethod
        def setValueOfCurChar(var, value):
            Anonymous50000_data_simplifier.setValueOfChar(Anonymous50000_var.gallery_anonymous50000_selected_char, var, value)

        @staticmethod
        def giveMeSortedPlease():
            sorted_key = {}
            simplified_dict = Anonymous50000_data_simplifier.getAllVarOfCurChar()
            for var in simplified_dict.keys():
                sorted_key[var] = simplified_dict[var]["name"]
            sorted_key = sorted(sorted_key, key=sorted_key.get)
            return sorted_key
