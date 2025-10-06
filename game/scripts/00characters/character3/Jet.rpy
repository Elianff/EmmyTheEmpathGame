label character3:
    if toPlayJetIntro:
        hide screen basement
        scene bg basement with fade
        show jet neutral
        $ item_clicked = True
        e "JET!! Good Morning."
        j "..."
        show jet angry
        "Jet murmers something under his breath."
        j "Not you again.."
        e "Yes me again!"
        e "How's the...wea- well basement?"
        j "It's a basement."
        e "So it's basementy?"
        j "...Leave me alone already."
        #emmy sad
        #emmy happy
        e "Don't be a grump!"
        e "We're going to be living under the same roof."
        j "We HAVE been living under the same roof."
        j "We just didn't see each other."
        j "And I wish I could go back to that."
        e "Wow! That's very rude."
        e "I know what will cheer you up!"
        show jet neutral
        j "Oh really?"
        j "What?"
        e "A song and dance!"
        show jet angry
        j "NO ABSOLUTELY NOT."
        j "LEAVE."
        $ item_clicked = False
        $ toPlayJetIntro = False
        jump explore_basement
    elif toPlayUnlockPart2:
        jump character3part2
    else: 
        $ item_clicked = True
        j "I don't want to talk to you.."
        $ item_clicked = False
        jump explore_basement

    return

label character3part2:
    if toPlayJetInquiry:
        hide screen basement
        scene bg basement
        show jet neutral 
        e "So..."
        e "Jet."
        e "How DID you die?"
        show jet angry
        j "Seriously?"
        j "Why would you ask me that?"
        j "Read the room."
        e "There are no words on the walls though!"
        show jet neutral
        j "..."
        j "If I tell you, will you leave me alone?"
        e "..Of course!"
        "WINK"
        j "I killed myself."
        e "Oh!"
        show jet angry
        j "You have a problem?"
        e "No I don't but.."
        e "Why?"
        j "Why should I tell you?"
        j "I told you... now leave me alone."
        "He killed himself..."
        "But I don't know why."
        "Maybe if I recreate his death.."
        "I'll understand him better?"
        "I can't die anymore, but I can still feel phantom pains."
        "I just need to find a means to kill myself."
        $ toPlayJetInquiry = False
        $ toPlayJetDeath = True

        jump explore_basement
    if toPlayJetEnd:
        scene basement
        show jet neutral
        j "So you came.."
        "Jet was holding a dusty guitar."
        "Who knows how old it was."
        e "Yep!"
        e "I'm so excited to hear you play Jet!"
        j "..."
        j "Well."
        j "Your loss."
        "And so he played."
        show jet happy
        "Was this what his parent's didn't support?"
        "His playing was beautiful and so was his dream."
        "He probably thinks his dream can't come true anymore."
        "That he would never be heard, that his playing was not good enough."
        "But I think for right now, he's happy."
        "He finished playing and looked over apprehensively"
        e "That was..."
        show jet neutral
        j "..."
        e "AMAZING!"
        e "Jet you're like super good!"
        e "Oh my god WOW!"
        j "..."
        j "Are you just saying that?"
        e "JUST SAYING THAT?"
        e "JUST SAYING THAT?!?!?!"
        e "Jet I am now your biggest fan."
        show jet happy
        j "Ha you might be my only fan."
        show jet neutral
        e "BIGGEST FAN."
        j "Fine..."
        j "..."
        show jet happy
        j "Thanks.."
        j "I guess"
        "He hid a self satisfactory smile."
        show jet neutral
        e "Can you teach me?"
        j "Teach you?"
        e "Yeah! Teach me how to play an instrument."
        e "We can start a band!"
        e "Maybe we can play for the others."
        j "...You.."
        show jet sad
        j "You're really nice."
        j "I don't...know how to feel about that."
        e "Do you hate that?"
        "He sighs."
        show jet happy
        j "No."
        j "Fine I'll teach you."
        show jet angry
        j "But annoy me once and I'm kicking you out."
        e "Okayyyy!"
        "Heh he won't kick me out."
        "And that's the end of this route."
        "But everything else is under development..."
        "So that's all!"
        "Thanks for playing!"
        jump go_to_main_menu
    else:
        j "..."
        jump explore_basement