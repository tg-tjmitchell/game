init python:
    Room(**{
    "name": "victorsafehouse",
    "display_name": "Victor's Safehouse",
    "exits": ["map"],
    "conditions": [
        'not Room.find("victorsafehouse").hidden',
        HeroTarget(
            IsGender("female"),
            ),
        PersonTarget("victor",
            Not(IsHidden()),
            IsRoom("victorsafehouse"),
            Not(IsActivity("sleep")),
            ),
        ],
    "music": "music/TeknoAXE/simple_metal.ogg",
    "valid": False,
    "outfit": "casual",
    })

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
