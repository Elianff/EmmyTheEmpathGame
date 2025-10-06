label basement:

    show screen basement 
    $ main_dialogue_playing = True
    
    "Haha he always hangs out around here."

    $ main_dialogue_playing = False
    $ item_clicked = False
    call explore_basement 

    return



label explore_basement :
    if (not toPlayMaeveIntro and not toPlayXaviaIntro and not toPlayJetIntro and not toPlayUnlockPart2):
            $ item_clicked = True
            "Tough crowd.."
            "I've already been a ghost for a bit.."
            "And none of them have warmed up to me."
            "I guess it comes with the territory."
            "But how do I get them to like me...?"
            "!"
            "I need to use the power of empathy."
            "Let me go ask how they died."
            "I'm sure they'll appreciate the reminder."
            $ item_clicked = False
            $ toPlayUnlockPart2 = True
            $ toPlayJetInquiry = True

    window hide
    show screen basement 
    $ item_clicked = False
    $ renpy.pause(hard=True)
    

    
            
    return

label toolbox:
    $ item_clicked = True
    if toPlayJetDeath:
        $ item_clicked = True
        "This toolbox has hammers, wrenches, a rope, a boxcutter..."
        "A lot of stuff."
        "I look at Jet looking at me from across the room."
        j "What...are you doing?"
        e "Oh you know, browsing?"
        j "For tools?"
        j "Are you planning on fixing this house?"
        e "Ahaha yeah sure."
        e "Say what tool is the best to hmmm"
        e "Hypotheticallykillyourself."
        j "..."
        e "..."
        j "You're already dead."
        j "Why die another time?"
        e "Are you happier now that you're dead?"
        j "..."
        j "Piss off."
        "WOW."
        j "To answer your question."
        j "The rope."
        j "Now leave me alone."
        "I take the rope and head back to my room."

        show screen bedroom

        "What...am I supposed to do with this..."
        "I want to understand Jet.."
        "But he won't tell me anything.."
        "This death can be an oppurtunity."
        "I tie the rope to the ceiling and put my neck through."
        "The door bursts open."
        hide screen bedroom
        scene bedroom
        show jet angry
        j "Oh my god.."
        j "What in the actual world are you doing...?"
        "He yanks my head out of the rope."
        j "Are you crazy??"
        e "But..I'm already dead."
        "He pauses and just sighs."
        show jet neutral
        j "You'll still feel it."
        j "And it's not a fun feeling."
        e "You...care about me?"
        show jet angry
        j "WHAT? NO!"
        show jet sad
        j "I just..."
        j "Don't want you to feel the same pain I felt."
        e "So just tell me about yourself."
        e "Just tell me why."
        show jet angry
        j "God you're really pushy."
        j "Have you considered that you DON'T have to understand everyone."
        j "That you DON'T have to be friends with every single person?"
        e "..."
        "Have I considered that?"
        "Maybe."
        "But I want to..?"
        "I want to be friends with everyone."
        "I want them to like me."
        e "I just want you to like me."
        show jet sad
        j "..."
        j "Why me..?"
        j "There are other ghosts in the house."
        j "Are they not enough?"
        e "You're cool."
        j "Ha is that all?"
        e "You're like really tough."
        e "You don't force yourself to be nice.."
        e "I just think you're cool."
        e "I wish I was more..like you?"
        j "..Trust me you're better off not being like me."
        j "I don't force myself to be nice because I'm NOT nice."
        j "I've been terrible to you, remember?"
        e "I really don't mind."
        show jet neutral
        j "..You're a pushover..You know that?"
        e "I realize."
        e "Will you tell me about you?"
        j "There's nothing much to say."
        j "I lived and I died."
        j "Same for you, same for everyone."
        e "..."
        "He rolls his eyes."
        j "I was born in this house, had a mom and a dad, played my guitar."
        e "You play the guitar?"
        j "Yup. Lead guitarist in a band."
        e "THAT'S SO COOL!"
        show jet happy
        j "Hah don't get your hopes up."
        show jet sad
        j "Our band never left the basement."
        e "But I'm sure you had plenty of supporters!"
        e "Like your parents!"
        j "..."
        j "Well you would be surprised."
        show jet happy
        "He smiled mirthfully."
        show jet sad
        j "They didn't support me doing music."
        j "Wanted me to be a lawyer or doctor."
        e "But you didn't.."
        show jet angry
        j "Hell no."
        j "That's boring."
        j "I was a terrible student, an even worse son, and apparently a subpar musician."
        j "And when you put the pieces together."
        show jet sad
        j "It shouldn't come to a surprise..."
        j "I just couldn't anymore.. you know..?"
        j "I couldn't do the same thing over and over."
        j "One college rejection, another show cancelation."
        j "..."
        j "And even in death, I have to float these halls."
        j "Every."
        j "Single."
        show jet angry
        j "Day."
        e "..."
        show jet happy
        j "Is that pathetic?"
        j "Is your perception of me shattered?"
        show jet sad
        e "Not at all."
        e "I just think you're too hard on yourself."
        e "I don't know your full story."
        e "But thank you for telling me part of it."
        e "What if you perform for me?"
        show jet neutral
        e "I promise I'll be your biggest fan!"
        j "..."
        j "Fine."
        j "Meet you in the basement."
        j "Don't regret this."
    
        $ toPlayJetDeath = False
        $ item_clicked = False
        $ toPlayJetEnd = True

        jump explore_bedroom
    else:
        $ item_clicked = True
        "Ha some tools."
        $ item_clicked = False
    call explore_basement
    return

