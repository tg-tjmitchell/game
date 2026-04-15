default wait_duration_wait = ""

# init -2 python:
#    Activity(**{
#        "name": "advancedwait",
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
#        "display_name": "Advanced Wait",
#        "icon":"wait",
#        "label": "advanced_wait"
#        })

label advanced_wait:
    menu:
        "Cancel" if True:
            $ wait_duration_wait = 0
        "1 Hour" if True:
            $ wait_duration_wait = 1
        "2 Hour" if True:
            $ wait_duration_wait = 2
        "3 Hour" if True:
            $ wait_duration_wait = 3
        "4 Hour" if True:
            $ wait_duration_wait = 4
        "5 Hour" if True:
            $ wait_duration_wait = 5
        "6 Hour" if True:
            $ wait_duration_wait = 6
        "12 Hour" if True:
            $ wait_duration_wait = 12
        "1 Day" if True:
            $ wait_duration_wait = 24
        "Original wait" if True:
            Call "wait"
            Jump "wait_bored"

    $ game.pass_time(wait_duration_wait)
    pause 0.1
    return
