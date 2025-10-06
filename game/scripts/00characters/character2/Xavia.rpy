label character2:
    if toPlayXaviaIntro:
        $ item_clicked = True
        e "GOOD MORNING!!"
        x "..."
        x "Um... Emmy, you're going to wake Saige up."
        e "Oh! Uh I'm sorry.."
        s "WAHHHH WAHHH"
        x "Oh no... it's okay Saige."
        x "Sorry for waking you."
        s "WAHH WAHHH"
        x "Oh no..."
        "Xavia sighs and rubs her forehead."
        x "Sorry Emmy, I need to calm Saige..."
        e "Ah.."
        e "I understand!"
        e "There's no need to apologize!"
        s "WAHHHH"
        x "There there..."
        $ item_clicked = False
        $ toPlayXaviaIntro = False
        jump explore_parentRoom
    elif toPlayUnlockPart2:
        jump character2part2
    else:
        $ item_clicked = True
        s "WAHHHHH"
        $ item_clicked = False
        jump explore_parentRoom

    return

label character2part2:
    "To be continued"

    jump explore_parentRoom
    