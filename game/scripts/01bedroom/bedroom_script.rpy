


# The game starts here.

label start:


    show screen bedroom


    $ main_dialogue_playing = True
    "(Hi it's me the author.)"
    "(A warning that this game is severely unfinished.)"
    "(I had a midterm to study for so the only thing I locked in for was one character.)"
    "(I did do a point and click thing so yay.)"
    "(But thanks for playing anyway :)"
    "(Now back to the game)"
    "My name is Emmy!!"
    "I'm what some may call... heh an empath."
    "But I'm also lowkey dead."
    "That's why I'm haunting the home I used to live in."
    "But apparently I'm not the first."
    "There are so many ghosts wandering the halls, and I'm just another!"
    "I should go say good morning!"
    $ main_dialogue_playing = False
    
    #so here's the vision.
    #We are in player bedroom and there will be arrow
    # room layout:
    # bed -> hallway ->parents
    #        downstairs/    |bathroom
    #    living room|  \ kitchen
    #6-7 rooms

    call explore_bedroom




    

    label backpack:

        $ item_clicked = True
        "Oh wow my old backpack."
        "..."
        "Anyway! I no longer need to go to school."
        "Stop looking at it."
        $ item_clicked = False
        call explore_bedroom

    label portrait:
        $ item_clicked = True
        "A portait"
        $ item_clicked = False

        call explore_bedroom

    label bed:
        $ item_clicked = True
        "I don't need to sleep anymore."
        $ item_clicked = False

        call explore_bedroom

    label explore_bedroom:
        window hide
        show screen bedroom
        $ item_clicked = False
        $ renpy.pause(hard=True)
        

    
        return