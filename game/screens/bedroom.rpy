screen bedroom():

    tag game_background
    add "bedroom"

    
    imagebutton auto "images/bedroom/bed_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True),Call("bed")] # Or Call("my_function")
        sensitive ((not item_clicked) and not main_dialogue_playing)
            
    imagebutton auto "images/bedroom/backpack_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("backpack")]
        sensitive ((not item_clicked) and not main_dialogue_playing)

    imagebutton auto "images/bedroom/bedportrait_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("portrait")]
        sensitive ((not item_clicked) and not main_dialogue_playing)

    
    imagebutton auto "images/bedroom/bedArrowRight_%s.png":
        focus_mask True
        action [SetVariable("item_clicked",True), Call("hallway")]
        sensitive ((not item_clicked) and not main_dialogue_playing)

    