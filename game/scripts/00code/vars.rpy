default item_clicked = False
default main_dialogue_playing = False


define e = Character("Emmy")
define j = Character("Jet")
define m = Character("Maeve")
define x = Character("Xavia")
define s = Character("Saige") #the baby



#Maeve
#should play in beginning 
default toPlayMaeveIntro = True
default toPlayMaevePart2 = False

#Xavia
default toPlayXaviaIntro = True
default toPlayXaviaPart2 = False


#Jet
default toPlayJetIntro = True
default toPlayJetInquiry = False
default toPlayJetDeath = False
default toPlayJetEnd = False

#all
default toPlayUnlockPart2 = False


label go_to_main_menu:
    $ MainMenu(confirm=False)()


