label hallway:

    show screen hallway 

    $ main_dialogue_playing = True
    "The hallway."

    $ main_dialogue_playing = False
    $ item_clicked = False

    call explore_hallway




label explore_hallway:
    window hide
    show screen hallway
    $ item_clicked = False
    $ renpy.pause(hard=True)
    

    
    return







   