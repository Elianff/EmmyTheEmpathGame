label parentroom:
    show screen parentRoom 
    $ main_dialogue_playing = True
    "...This was my parent's room."
    "Oh look!"
    "A fellow ghost!"
    $ main_dialogue_playing = False

    $ item_clicked = False

    call explore_parentRoom

    return



label explore_parentRoom:
    if (not toPlayMaeveIntro and not toPlayXaviaIntro and not toPlayJetIntro and not toPlayUnlockPart2):
            $ item_clicked = True
            "Tough crowd.."
            "I've already been a ghost for a bit.."
            "And none of them have warmed up to me."
            "I guess it comes with the territory."
            "But how do I get them to like me...?"
            "!"
            "I need to use the power of empathy."
            "Let me go ask how they died."
            "I'm sure they'll appreciate the reminder."
            $ item_clicked = False
            $ toPlayUnlockPart2 = True
            $ toPlayJetInquiry = True

    window hide
    show screen parentRoom
    $ item_clicked = False
    $ renpy.pause(hard=True)
    

    
    return


label parentbed:
    $ item_clicked = True
    "Where my parents used to sleep?"
    "I wonder how they're doing..."
    "Do they miss me?"
    $ item_clicked = False

    call explore_parentRoom

    return



