init:
    $ renpy.write_log("Loading DLC: LIVELY")
init -50:
    if not hasattr(store, "DLCS"):
        $ DLCS = {}
    $ DLCS["lively"] = "26.3.1"
    $ persistent.lively_bg = True if persistent.lively_bg is None else persistent.lively_bg

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
