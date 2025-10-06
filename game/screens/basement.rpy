screen basement():
    tag game_background
    add "basement"

    imagebutton auto "images/basement/toolbox_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("toolbox")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)


    imagebutton auto "images/basement/character3_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("character3")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/basement/basementarrow_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("livingroom")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    