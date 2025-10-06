label kitchen:

    show screen kitchen 
    $ main_dialogue_playing = True
    
    "Oh look! Someone's here!"
    $ main_dialogue_playing = False
    $ item_clicked = False

    call explore_kitchen

    return



label explore_kitchen:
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
    show screen kitchen
    $ item_clicked = False
    $ renpy.pause(hard=True)
    

    
    return

label fridge:
    $ item_clicked = True
    "Yummy!"
    $ item_clicked = False
    call explore_kitchen
    return

label oven:
    $ item_clicked = True
    "Oddly enough I can still feel the heat."
    "In the afterlife, I found out that we can still feel pain."
    "Like what's even the point."
    $ item_clicked = False

    call explore_kitchen
    return