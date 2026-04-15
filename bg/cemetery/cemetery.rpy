init python:
    Room(**{
    "name": "cemetery",
    "hours": (22, 3),
    "conditions": [
        'not Room.find("cemetery").hidden',
        IsHour(22, 3),
        ],
    "display_name": "Cemetery",
    "exits": ["map"],
    "music": "music/TeknoAXE/simple_metal.ogg",
    "valid": False,
    "outfit": "casual",
    })

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
