label character1:
    if toPlayMaeveIntro: 
        $ item_clicked = True
        e "Mauve!! Good Morning!!"
        "Mauve didn't look up."
        "She was looking at her hand and muttering."
        e "Mauve?"
        m "I'm sorry. I'm sorry. I'm sorry."
        e "You're sorry?"
        e "Do you need some help or..or like someone to listen?"
        "Her eyes slowly turned to make contact."
        m "Mom. Is that you?"
        e "No Mauve!"
        e "It's me!"
        e "Emmy!"
        m "I'm sorry... I'm sorry...I'M SORRY."
        "..."
        "How could I get her to listen to me..?"

        $ item_clicked = False
        $ toPlayMaeveIntro = False
        jump explore_kitchen
    elif toPlayUnlockPart2:
        jump character1part2

    else:
        $ item_clicked = True
        m "I'm sorry..."
        $ item_clicked = False
        jump explore_kitchen
    

    return

label character1part2:
    "To be continued"
    jump explore_kitchen

    