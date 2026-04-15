init 999 python:
    class Anonymous50000_file_facade:
        relativeFileLocation = '/game/mod/Anonymous50000_Gallery/settings.json'

        @staticmethod
        def loadSettingsToPersistent():
            import json

            Anonymous50000_output.infoPrint("Started loading settings")
            if persistent.anonymous50000_data:
                Anonymous50000_var.data = copy.deepcopy(persistent.anonymous50000_data)
            else:
                persistent.anonymous50000_data = copy.deepcopy(steady_anonymous50000_data)
                Anonymous50000_var.data = copy.deepcopy(steady_anonymous50000_data)
                renpy.save_persistent()
            if Anonymous50000_var.data.get("version") != "26.3.0_6.1.9_0.14a":

# Check if lengths are the same ( elegant example )
# if len(persistent.anonymous50000_data) != len(steady_anonymous50000_data):
#    print(False)
# else:

    # Compare each key and value
    # for key in persistent.anonymous50000_data:
    #    if key not in steady_anonymous50000_data or persistent.anonymous50000_data[key] != steady_anonymous50000_data[key]: # attention to the nested dictionaries
    #        print(False)
    #        break
    # else:
        # This runs only if no mismatches are found
        # print(True)
            # needed 4 hero init
            # if Anonymous50000_var.data is None or not ["first_name"] in Anonymous50000_var.data["characters"]["hero"]["variables"]["common"].values():
                persistent.anonymous50000_data = copy.deepcopy(steady_anonymous50000_data)
                Anonymous50000_var.data = copy.deepcopy(steady_anonymous50000_data)
                renpy.save_persistent()
            # Anonymous50000_output.debugPrint("config.basedir : " + config.basedir.replace("\\", "/"))
            # Anonymous50000_output.debugPrint("full file location : " + config.basedir.replace("\\", "/") + Anonymous50000_file_facade.relativeFileLocation)

            """
            try:
                # Opening JSON file
                f = renpy.file(Anonymous50000_file_facade.relativeFileLocation.replace("/game/", ""))

                # returns JSON object as
                # a dictionary
                Anonymous50000_var.data = json.load(f)

                # Iterating through the json
                # list

                # Closing file
                f.close()

            except Exception as e:
                Anonymous50000_output.errorPrint(e)
            """

            # Anonymous50000_output.infoPrint(Anonymous50000_file_facade.relativeFileLocation.replace("/game/", ""))
            Anonymous50000_output.infoPrint("Ended loading settings with success")

        @staticmethod
        def saveJSON():
            import json

            Anonymous50000_output.infoPrint("Starting to save settings")
            # Anonymous50000_output.debugPrint("config.basedir : " + config.basedir.replace("\\", "/"))
            # Anonymous50000_output.debugPrint("full file location : " + config.basedir.replace("\\", "/") + Anonymous50000_file_facade.relativeFileLocation)

            """
            try:
                f = open(config.basedir.replace("\\", "/") + Anonymous50000_file_facade.relativeFileLocation, 'w')
                jsonString = json.dumps(Anonymous50000_var.data)
                f.write(jsonString)
                f.close()
            except Exception as e:
                Anonymous50000_output.errorPrint(e)
            """

            # Anonymous50000_output.infoPrint(Anonymous50000_file_facade.relativeFileLocation.replace("/game/", ""))
            persistent.anonymous50000_data = Anonymous50000_var.data
            # Anonymous50000_output.infoPrint("Saving settings success")
