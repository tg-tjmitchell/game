init 998 python:
    class Anonymous50000_output:
        prefix = "[Anonymous50000_gallery] "
        debug = "Debug : "
        info = "Info : "
        error = "Error : "
        debugging = True

        def __init__(self):
            pass

        @staticmethod
        def debugPrint(string):
            if Anonymous50000_output.debugging:
                print(Anonymous50000_output.prefix + Anonymous50000_output.debug, string)

        @staticmethod
        def infoPrint(string):
            print(Anonymous50000_output.prefix + Anonymous50000_output.info, string)

        @staticmethod
        def errorPrint(string):
            print(Anonymous50000_output.prefix + Anonymous50000_output.error, string)
