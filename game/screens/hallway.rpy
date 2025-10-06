screen hallway():
    tag game_background
    add "hallway"


    imagebutton auto "images/hallway/parentDoor_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("parentroom")]  #, Call("parentRoom")
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/hallway/bathroomDoor_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("bathroom")] 
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/hallway/hallwayArrow_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("livingroom")] #Call("downstairs")
        sensitive ((not item_clicked) and not main_dialogue_playing)

    