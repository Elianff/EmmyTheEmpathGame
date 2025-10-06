label bathroom:

    show screen bathroom 
    $ main_dialogue_playing = True
    "Wowie the bathroom."
    "I don't know why I'm here though."
    "I don't need to go anymore."
    $ main_dialogue_playing = False


    $ item_clicked = False

    call explore_bathroom

    return



label explore_bathroom:
    window hide
    show screen bathroom
    $ item_clicked = False
    $ renpy.pause(hard=True)
    

    
    return

label mirror:
    $ item_clicked = True
    "Wowzas that's me! Emmy!"
    $ item_clicked = False
    call explore_bathroom
    return

label bathtub:
    $ item_clicked = True
    "Are you implying I stink..?"
    $ item_clicked = False

    call explore_bathroom
    return