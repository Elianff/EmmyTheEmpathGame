screen bathroom():
    tag game_background
    add "bathroom"


    imagebutton auto "images/bathroom/mirror_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("mirror")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)


    imagebutton auto "images/bathroom/bathtub_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("bathtub")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/bathroom/bathroomArrowRight_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("hallway")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)