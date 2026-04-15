init python:
    Room(**{
    "name": "mansion",
    "exits": ["map", "mansionentrance"],
    "conditions":[
        IsDone("cherie_event_01"),
        HeroTarget(
            Not(OnDate()),
            IsGender("male"),
            ),
        Or(
            InInventory("dwayne_corpse"),
            InInventory("aletta_gun"),
            PersonTarget("cherie",
                HasRoomTag("mansion"),
                Not(IsActivity("sleep")),
                )
            ),
        ],
    "display_name": "Mansion",
    "outfit": "casual",
    "tags": ["mansion"],
    })

# Decompiled by unrpyc {v2.0.4}: https://github.com/CensoredUsername/unrpyc master 02/23/26
# Modified by JoeLurmel with INCETON
