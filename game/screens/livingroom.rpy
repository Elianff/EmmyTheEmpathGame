screen livingroom():
    tag game_background
    add "livingroom"

    imagebutton auto "images/livingroom/couch_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("couch")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)


    imagebutton auto "images/livingroom/tv_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("tv")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/livingroom/basementdoor_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Jump("basement")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/livingroom/livingroomArrow_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("kitchen")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/livingroom/stairsArrow_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("hallway")]  
        sensitive ((not item_clicked) and not main_dialogue_playing)
