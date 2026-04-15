# Time Corntol -> clvngs was here
# define cheatstatus = False (unused)
# define atcm_extra = False (unused)
# default fer_override = False (unused)
# class: Girl
default fer_over_aletta = False
default fer_over_alexis = False
default fer_over_amy = False
default fer_over_angela = False
default fer_over_anna = False
default fer_over_audrey = False
default fer_over_ayesha = False
default fer_over_bree = False
default fer_over_camila = False
default fer_over_cassidy = False
default fer_over_cherie = False
default fer_over_claire = False
default fer_over_emma = False
default fer_over_hanna = False
default fer_over_harmony = False
default fer_over_kat = False
default fer_over_kiara = False
default fer_over_kleio = False
default fer_over_kylie = False
default fer_over_lavish = False
default fer_over_lexi = False
default fer_over_minami = False
default fer_over_morgan = False
default fer_over_palla = False
default fer_over_reona = False
default fer_over_samantha = False
default fer_over_sasha = False
default fer_over_shiori = False
# violaine    # Natalie
default argsfod = "casual"
# class: Guy
# default fer_over_danny = False
# default fer_over_dwayne = False
# dylan
# jack
# master
# mike
# ryan
# scottie
# shawn
# victor
# default fmod = 0 (unused)
default fmod_aletta = 0
default fmod_alexis = 0
default fmod_amy = 0
default fmod_angela = 0
default fmod_anna = 0
default fmod_audrey = 0
default fmod_ayesha = 0
default fmod_bree = 0
default fmod_camila = 0
default fmod_cassidy = 0
default fmod_cherie = 0
default fmod_claire = 0
default fmod_emma = 0
default fmod_hanna = 0
default fmod_harmony = 0
default fmod_kat = 0
default fmod_kiara = 0
default fmod_kleio = 0
default fmod_kylie = 0
default fmod_lavish = 0
default fmod_lexi = 0
default fmod_minami = 0
default fmod_morgan = 0
default fmod_palla = 0
default fmod_reona = 0
default fmod_samantha = 0
default fmod_sasha = 0
default fmod_shiori = 0
default fmod_danny = 0
default fmod_dwayne = 0
define timemod = {
    "AM", "PM"
    }
define AMPM = "AM"
define amatcm = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
    ]
define pmatcm = [
    12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
    ]
define datcm1 = [
    1, 2, 3, 4, 5, 6, 7
    ]
define datcm2 = [
    8, 9, 10, 11, 12, 13, 14
    ]
define datcm3 = [
    15, 16, 17, 18, 19, 20, 21
    ]
define datcm4 = [
    22, 23, 24, 25, 26, 27, 28
    ]
define datcm5 = [
    29, 30, 31
    ]

#rewind Forward
default wait_duration = ""
define advancedtimeforward = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24
    ]
define advancedtimerewind = [
    24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
    ]
define liteftime = [
    1, 2, 3, 6, 12, 24
    ]
define litertime = [
    24, 12, 6, 3, 2, 1
    ]

#UI Mod
default experimental_cheat = False
default exp_mod_menu = False
define timeuimod = [
    0,1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23
    ]
define dateuimod = [
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29,30, 31
    ]


style atcm_button_text is text:
    font "gui/fonts/Palanquin_Dark/PalanquinDark-Medium.ttf"
    color "#ffffff"
    hover_color "#828282"
    selected_color "#0099ff"
    selected_hover_color "#0099ff"
    ypos -8

style atcm_button_text2 is text:
    font "gui/fonts/Palanquin_Dark/PalanquinDark-Medium.ttf"
    color "#ffffff"
    hover_color "#828282"
    selected_color "#ffffff"
    selected_hover_color "#0099ff"
    ypos -8

style atcm_cheats_button is button:
    idle_background Frame("gui/button_idle.png", Borders(5, 5, 5, 5))
    hover_background Frame("gui/button_hover.png", Borders(5, 5, 5, 5))
    xfill True
    yalign 0.5

style atcm_title_frame is frame:
    background Frame("gui/pname_box.png", Borders(5, 5, 5, 5))
