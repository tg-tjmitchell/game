init:
    $ renpy.write_log("Loading DLC: FAFWM")
init -50:
    if not hasattr(store, "DLCS"):
        $ DLCS = {}
    $ DLCS["fafwm"] = "26.3.1"

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
