label livingroom:

    show screen livingroom 
    $ main_dialogue_playing = True
    "The living room!"
    "Little does it know I'm.. well dead."
    $ main_dialogue_playing = False
    $ item_clicked = False

    call explore_livingroom

    return



label explore_livingroom:
    window hide
    show screen livingroom 
    $ item_clicked = False
    $ renpy.pause(hard=True)
    

    
    return

label couch:
    $ item_clicked = True
    "My couch!"
    $ item_clicked = False
    call explore_livingroom
    return

label tv:
    $ item_clicked = True
    "I guess I have the rest of the afterlife to watch tv.."
    $ item_clicked = False

    call explore_livingroom
    return