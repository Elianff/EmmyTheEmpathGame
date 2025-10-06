screen parentRoom():
    tag game_background
    add "parentroom"


    imagebutton auto "images/parentroom/parentbed_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("parentbed")]  #, Call("parentRoom")
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/parentroom/character2_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("character2")] 
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/parentroom/parentArrow_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("hallway")] #Call("downstairs")
        sensitive ((not item_clicked) and not main_dialogue_playing)