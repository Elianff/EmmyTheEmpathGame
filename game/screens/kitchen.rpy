screen kitchen():
    tag game_background
    add "kitchen"

    imagebutton auto "images/kitchen/fridge_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("fridge")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)


    imagebutton auto "images/kitchen/oven_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("oven")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/kitchen/character1_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("character1")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/kitchen/kitchenArrowLeft_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("livingroom")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)