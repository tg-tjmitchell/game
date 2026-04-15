init python:
    Room(**{
    "name": "restaurant",
    "exits": ["map"],
    "conditions":[
        IsHour(18, 23),
        HeroTarget(
            Not(OnDate()),
            IsGender("male"),
            ),
        PersonTarget("cherie",
            ),
        ],
    "display_name": "Restaurant",
    "outfit": "date",
    })

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
