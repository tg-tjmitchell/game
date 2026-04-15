default wait_duration_rew = ""

# init -2 python:
#    Activity(**{
#        "name": "RewindTime",
#        "duration": 0,
#        "conditions": [
#            HeroTarget(
#        #        Not(IsActivity("interact")),
#        #        MinStat("energy", 0),
#        #        MinStat("hunger", 0),
#        #        MinStat("grooming", 0),
#        #        MinStat("fun", 0),
#        #        ),
#            ],
#        "display_name": "Rewind Time",
#        "icon":"wait",
#        "label": "rewind_time"
#        })

label rewind_time:
    menu:
        "Cancel" if True:
            $ wait_duration_rew = 0
        "-1 Hour" if True:
            $ wait_duration_rew = -1
        "-2 Hour" if True:
            $ wait_duration_rew = -2
        "-3 Hour" if True:
            $ wait_duration_rew = -3
        "-4 Hour" if True:
            $ wait_duration_rew = -4
        "-5 Hour" if True:
            $ wait_duration_rew = -5
        "-6 Hour" if True:
            $ wait_duration_rew = -6

    $ game.pass_time(wait_duration_rew)

    pause 0.1
    return
