# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define f = Character("???", window_background=Frame("gui/brainrotdialogue.png"),  namebox_background=Frame("gui/namebox_brainrotchan.png"))
define a = Character("You", color = "#434499")
define b = Character("BrainRot Chan", window_background=Frame("gui/brainrotdialogue.png"),  namebox_background=Frame("gui/namebox_brainrotchan.png"))
define c = Character("???", window_background=Frame("gui/textboxhelen.png"),  namebox_background=Frame("gui/namebox_helen.png"))
define d = Character("Helen", window_background=Frame("gui/textboxhelen.png"),  namebox_background=Frame("gui/namebox_helen.png"))

# The game starts here.


label start:

    stop music fadeout 0.5

    #Day 1 title card and sfx

    a "..."

    #Bed Shuffling Noises

    a "Huh..."

    scene earlyroom1 with dissolve

    play sound "audio/bedmovement.mp3" volume 0.5

    #Show phone with modified time

    a "I'm up earlier than usual..."

    a "I guess..."

    a "I could... get up early..."

    a "Maybe actually start taking my exercise schedule seriously..."

    a "Or actually finish the overdue stuff on the LMS..."

    a "..."

menu:

    "Be Productive":
        jump same

    "Sleep In":
        jump same

label same:

    a  "..."

    a "Who am I kidding..."

    a "I've done the same thing for the past six months after waking up."

    a "Promising to wake up at a reasonable time before deciding its too much work and end up sleeping in..."

    a "Why would today be any different?"

    a "..."

    a "Why would I want it to be different?"

    a "I always ask myself questions like these in my head..."

    a "But I never really sit down to think about the answers..."

    a "I just keep it in the back of my mind..."

    a "Until I inevitably ask myself the same questions again when I start feeling like this..."

    a "..."

    "You tune out your thoughts, not wanting to put in the effort to think about anything too deeply before letting sleep take you over again."

    a "..."

    play sound "audio/bedmovement.mp3" volume 0.5

    "..."

    scene afternoon with dissolve

    a "Huh..."

    a "It's a bit past noon already huh..."

    a "For all that self-depricating talk about not wanting to be productive earlier..."

    a "I just kind of get up anyway..."

    a "I guess there's still a part of me that feels like it owes it to myself to try..."

    a "Fine..."

    #bed shuffling noises
    play sound "audio/bedmovement.mp3" volume 0.5

    #door unlocking sound
    play sound "audio/dooropen.mp3" volume 0.5

    #Change room to infront of bathroom

    scene bathroom with dissolve

    play music "audio/Dear Friend.mp3" volume 0.5 fadein 1.0

    "..."

    a "That's right..."

    a "I need a shower..."

    a "..."

menu:

    "Take a shower":
        jump same1

    "Maybe later":
        jump same1

label same1:

    a "I don't feel like it..."

    a "Maybe later..."

    play sound "audio/dooropen.mp3" volume 0.5

    scene sink with dissolve
    #change room to infront of sink

    a "..."

    a "I need to brush my teeth too..."

    a "..."

menu:

    "Brush my teeth":
        jump same2

    "Not feeling it":
        jump same2

label same2:

    a "No... it's fine..."

    a "I can also do that later..."

    #walking sounds

    play sound "audio/dooropen.mp3" volume 0.5

    scene kitchen with dissolve

    a "..."

    a "I'm starving..."

    a "..."

menu:

    "Make breakfast":
        jump same3

    "I can skip it":
        jump same3

label same3:

    a "I'm not feeling it as well..."

    play sound "audio/dooropen.mp3" volume 0.5

    scene pc with dissolve

    a "..."

    a "Oh..."

    a "That assignment was due days ago..."

menu:

    "Do it now":
        jump same4

    "Ignore it":
        jump same4

label same4:

    a "It’s fine… I can miss a few deadlines and still pass this class…"

    a "I was never the overachieving type anyway…"

    a "I might not even submit it at all…"

    a "..."

menu:

    "Go back to bed and start doomscrolling":
        jump same5

    "Go back to bed and start doomscrolling":
        jump same5

label same5:

    a "..."

    a "Why am I like this?"

    play sound "audio/dooropen.mp3" volume 0.5

    scene bed with dissolve

    play sound "audio/bedmovement.mp3" volume 0.5

    a "..."

menu:

    "Doomscoll on Instagram":
        jump same6

    "Doomscroll on Youtube Shorts":
        jump same6

label same6:

    "You start scrolling through your phone mindlessly once again, not caring about the hours going by or the work you have to do."

    #clock forward noise

    stop music fadeout 1.0

    a "..."

    play music "audio/Guitar on the Water.ogg" volume 0.5 fadein 1.0

    a "It's always like this..."

    "I can’t look away from my phone screen…"

    "Youtube Shorts, Tiktok, Instagram Reels…"

    "The moment I realize the reality of my situation and get even a sliver of motivation to pull myself together…"

    "I start sinking back into my bed, my brain telling me this shortform video about how Male Seahorses giving birth is definitely more important to hear about right now than learning how to reverse a linked list to complete my assignment..."

    "It’s a losing battle…"

    "I’m definitely…"

    "And utterly…"

    "Brainrotted…"

    #stop guitar on the water
    stop music fadeout 1.0

    scene beddark with dissolve

    a "..."

    #phone scrolling sound effect

    a "Stupid algorithm..."

    a "I've already clicked not interested on the same video minutes ago..."

    a "Stop showing me this..."

    a "..."

    f "Hey! I was watching that! Why’d you scroll?"

    "..."

    "...."

    "....."
    scene bedside with dissolve

    show brain sleepy with dissolve

    "..."

    #insert fabric sound effect when f appears

    f "What?"

    f "Why are you looking at me like that?"

    "..."

    a "AAAAAAAAAHH!" with vpunch

    play sound "audio/fallingsfx.mp3" volume 0.5

    hide brain sleepy with vpunch

    #Insert falling off of bed sound effect here

    "THUD"

    scene beddark with dissolve

    show braincross shock with dissolve

    f "Woah, are you okay?"

    a "Yeah, I’m fine. I just got a little scared…"

    a "…"

    play music "audio/Apple Kid's Theme.mp3" volume 0.5 fadein 1.0

    a "WAIT A GODDAMN MINUTE!" with vpunch



    hide braincross shock

    show braincross worried

    f "What?"

    a "What the hell are {i}you{/i} supposed to be?!" 

    hide braincross worried

    show brainhip pout

    f "Rude! Is that how you talk to someone you've just met?"

    a "No..."

    a "That's how I talk to someone who just appeared out of nowhere into my bed."

    f "…"

    hide brainhip pout 

    show braincross nervous 

    f "Ehehe… you’re right~ That is pretty weird."

    a "I’ve lost it."

    a "I’ve definitely lost it for real if I’m hallucinating an anime girl inside my room."

    hide braincross nervous

    show brainhip pout

    f "Who are you calling a hallucination?"

    f "I’m as real as it gets!"

    a "And it's actually responding to what I’m saying…"

    hide brainhip pout

    show braincross pout

    f "Hmph, you really are brainrotted if you can’t distinguish what’s real or not anymore."

    hide braincross pout

    show brainrelax speak

    f " If you don’t believe it then why don’t you give me a little touch?"

    "She slowly outstretches her hand towards you with an open palm."

    a "I’m even more convinced this is just my touched starved fantasies materializing from how delusional I’ve gotten after you said something like that."

    #a "(Oh Well… It wouldn’t hurt to try. You don’t see something like this every day I guess.)"

    #a "(I slowly reach out with my hand to tap her palm with my index finger.)"

    "You let out a sigh before reaching out with your hand to try to tap her palm with your index finger."

    "..."

    "...."

    "....."

    "There's nothing there."

    "Her image is overlapping where your hand is supposed to be."

    a "What the..."

    "You wave your hand back and forth."

    "..."

    "Still nothing."

    "You try to shake your head side to side."

    "..."

    "Her image is following the center of your vision."

    a "..."

    a "Yeah, this is freaking me out now..."

    hide brainrelax speak

    show brain pout

    f "You're thinking way too hard about this!"

    #a "(She’s real…)"

    #a "(I can feel a bit of warmth from the contact.)"

    #a "(Like actually touching another human being’s hand.)"

    #a "Okay… you’re definitely real…"

    a "..."

    a "I definitely need to go to a psych ward if my hallucinations are this realistic…"

    stop music fadeout 1.0

    play sound "notification.mp3" volume 0.5

    "Ding"

    hide brain pout

    show brainrelax worried

    f "What was that?"

    a "Oh, let me check..."

    a "..."

    a "It’s just a notification."

    a "I have a new assignment."

    hide brainrelax worried

    show brainrelax shock

    f "Oh, I see..."

    f "..."

    play music "audio/Shenanigans!.ogg" volume 0.5 fadein 1.0

    hide brainrelax shock

    show brainhip smirk

    f "You don't need to do it."

    a "..."

    a "Huh?"

    hide brainhip smirk

    show brainrelax smirk

    f "I said you don’t need to do it."

    a "Why?"

    f "Becauuuuuse..."

    f "Instead of doing something productive like that, you could be..."

    hide brainrelax smirk

    show braincross smirk

    f "Doomscrolling."

    a "…"

    a "Excuse me?"

    #a "You're..."

    #a "You're some kind of procrastination demon sent to tempt me into wasting more time on my phone instead of being productive."

    #a "Or maybe an advanced hologram the government is testing to fish information out of me."

    hide braincross smirk

    show brainhip smirk

    f "You heard me correctly."

    f "Don't do your tasks and just start scrolling through your feed again."

    a "..."

    a "I guess not going outside for a while has its toll..."

    hide brainhip smirk

    show braincross pout

    f "You still think I'm not real?!"

    hide braincross pout

    show brainrelax smirk

    f "Anyways, I'm bored. Keep scrolling already~"

    a "..."

    a "(The fact that I'm even having this conversation is probably a wake up call for me to stop procrastinating...)"

    a "(Or get a therapist...)"

    a "(But I would be lying if I said I wasn't tempted...)"

    a "(I really, {i}really{/i} don't wanna do my homework right now and she's just reinforcing that feeling...)"

label decide:

    a "(...)"

menu:

    "Do homework":
        jump decision1_a

    "Start Doomscrolling":
        jump decision1_b

label decision1_a:

    stop music fadeout 1.0

    $ decision = "study"

    a "Sorry..."

    a "You popping out of nowhere is probably a sign for me to lock in and actually do my homework."

    hide brainrelax smirk

    show braincross pout

    f "Boooo"

    hide braincross pout

    show brainhip pout

    f "Boo this man chat."

    a "..."

    a "Don't talk like that please... I'm gonna go to my pc now and get started."

    hide brainhip pout

    jump decision1_common

label decision1_b:

    stop music fadeout 1.0

    $ decision = "scroll"

    a "Yeah... I don't really feel like doing it, like, at all..."

    a "I'll just pretend that assignment isn't there and keep scrolling."

    hide brainrelax smirk

    show brainhip smirk

    f "Hehe~ I knew you'd see it my way."

    a "(I'm cooked...)"

    a "I'm low battery so I'll continue doomscrolling on my pc."

    hide brainhip smirk

    jump decision1_common


label decision1_common:

    show brain smile

    f "I'm coming with~"

    a "Do whatever you want I guess..."

    play sound "audio/dooropen.mp3" volume 0.5

    scene pc with dissolve
    
    "..."

    f "Wait a minute... what the hell is that?"

    a "What?"

    f "That thing on the bottom right!"

    a "..."

    f "..."

    scene activate

    a "..."

    f "..."

    show brain laugh

    play music "Apple Kid's Theme.mp3" volume 0.5 fadein 1.0

    play sound "catlaugh.mp3" volume 0.5

    a "..."

    a "I don't know if I should be surprised that you can change your sprite or be angry at the fact you're laughing at me because I'm too broke to activate windows."

    stop music fadeout 1.0

label bedroom:

    scene beddark with dissolve

    play sound "audio/bedmovement.mp3" volume 0.5
    

    if decision == "study":

        a "..."

        a "Somehow, I managed to get my work done..."

        a "I guess all it took was being afraid that I started developing schizophrenia by rotting in my bed for too long."

        show braincross pout with dissolve

        f "I already told you I'm real!"

        a "Right..."

        a "..."

        play music "Gentleness.ogg" volume 0.5 fadein 1.0

        a "Hey..."

        hide braincross pout

        show braincross worried

        f "Hm?"

        a "I'll probably sound crazy talking to..."

        a "Whatever you are..."

        a "But thanks for keeping me company."

        hide braincross worried

        show brainhip pout

        f "Psh, whatever. I'm definitely gonna try harder to get you to procrastinate tomorrow."

        a "..."

        a "Okay, I'll look forward to it."

        hide brainhip pout

        show brainrelax angry

        f "Hey wait a minute! Don't sleep yet idiot!"

        a "What? Why?"

        hide brainrelax angry

        show braincross pout

        f "You owe me for helping you lock in."

        a "..."

        a "Okay... what do you want?"

        hide braincross pout
        
        show brainrelax pout

        f "You still haven't called me by a proper name!"

        a "Oh..."

        a "Right... I guess I was too busy thinking you were a hallucination to think about that..."

        f "That's right, now I'm gonna make you call me something extra cringe for not doomscrolling earlier."

        a "(Uh oh...)"

        hide brainrelax pout

        show brain smile

        f "I want you to call me..."

        f "BrainRot..."

        hide brain smile

        show brain smirk

        f "BrainRot-Chan" #funny sound effect here

        stop music fadeout 1.0
    
    elif decision == "scroll":

        scene bed with dissolve

        play sound "audio/bedmovement.mp3" volume 0.5

        "..."
        
        "I didn't get anything done at all..."

        "I'm the worst..."

        "But I suck at taking accountability so I'm putting most of the blame on her."

        f "{i}Yaaaawn{/i}"

        play music "Time for Rest.ogg" volume 0.5 fadein 1.0

        show braincross smile with fade

        f "Wow, that was a good five hours of doomscrolling."

        hide braincross smile

        show braincross smirk

        f "Don't you agree?"

        a "I hate you..."

        a "Just for that, I'm calling you something cringe from now on."

        a "Let's see..."

        a "I got it!"

        a "I'll call you..."

        a "BrainRot-Chan"

        hide braincross smirk

        show braincross shock

        f "Brain-Rot?... Chan?"

        f "..."

        hide braincross shock

        show braincross smirk

        f "I like it..."

        f "It has a nice ring to it~"

        stop music fadeout 1.0

label day2:

    scene day2 with dissolve#text says day 2

    play soud "Transition 2.ogg" volume 0.5

    #play law and order 

    scene earlyroom1 with dissolve

    if decision == "study":

        a "..."

        a "Is it morning already...?"

        a "Ugh..."

        a "Even though I got some stuff done yesterday I guess that mountain of work I've been putting off isn't gonna magically go away after locking in once..."

        a "{i}sigh{/i}"

        a "Okay... time to head to my pc."

    elif decision == "scroll":

        a "Is it morning already...?"

        a "Ugh..."

        a "I did nothing yesterday and I'll probably do the same today..."

        a "No... I shouldn't think like that..."

        a "..."

        a"I'm pep talking myself right now but I'm already walking to my pc to start doomscrolling again..."

    scene door with dissolve

    play sound "audio/dooropen.mp3" volume 0.5

    a "..."

    a "Oh..."

    a "That's right..."

    a "I was hallucinating something yesterday..."

    a "..."

    a "I guess it was just a weird dream..."

    show brainhip angry with dissolve

    b "For the last time... I'm real!"

    play music "Idle Chatter.ogg" volume 0.5 fadein 1.0

    a "..."

    a "Right... sorry..."

    a "..."

    a "Now that I know I'm not hallucinating you, I definitely need to go to a doctor..."

    hide brainhip angry

    show brainrelax smile

    b "You? Going to the to doctor?"

    hide brain relax smile

    show brainrelax smirk

    b "Alone?"

    a "..."

    a "Yeah... you're right... definitely not happening..."

    play sound "audio/dooropen.mp3" volume 0.5

    scene pc with dissolve

    a "(Here I am once again in front of my pc.)"

    a "(Already itching to open my newsfeed on reddit and start scrolling instead of doing more homework.)"

    a "Although this time I've got a different problem."

    show brainrelax pout with dissolve

    b "Hey!"

    a "..."

    a "Hmm? What do you want? I'm busy."

    hide brainrelax pout

    show brainhip angry

    b "Yeah right, you were on that same screen for the last five minutes. You're anything but busy."

    a "..."

    a "You're right..."

    a "You still haven't answered my question. What do you want?"

    show brainhip smile

    b "I want to help you, duh."

    a "Help me how?"

    hide brainhip smile

    show brainhip smirk

    b "Oh, you know..."

    b "I couldn't help but notice you being distracted~"

    a "Distracted?"

    hide brainhip smirk

    show brainrelax smirk

    b "Especially after scrolling past that fan art of your favorite character on your feed."

    a "..."

    b "You know.... the spicy one..."

    a "..."

    a "Are you for real right now?"

    hide brainrelax smirk

    show brainrelax shock

    b "What?"

    a "Are you..."

    a "Are you trying to get me to start gooning?"

    hide brainrelax shock

    show brainrelax worried
    
    stop music fadeout 1.0

    b "..."

    b "...."

    b "......"


    hide brainrelax worried

    show brain freaky with dissolve

    play sound "suspense.mp3" volume 0.5

    b "YES! START GOONING!"

    b "FORGET YOUR ASSIGNMENT RIGHT NOW AND START JORKING IT!"

    b "C'MON DO IT!"

    a "..."

    a "What the hell is wrong with you dawg."

    a "(I probably shouldn't be surprised she talks like it has brain damage judging from yesterday's events...)"

    a "(I say that but she's not entirely wrong about me wanting to relieve myself.)"

    a "..."

label decide2:

menu:

    "Nah, I'm good.":
        jump decision2_a

    "She's right, NNN is over.":
        jump decision2_b

label decision2_a:

    $ decision2 = "No"



    play music "Idle Chatter.ogg" volume 0.5 fadein 1.0

    a "I'm good... maybe next time."

    hide brain freaky

    show brainhip angry
    
    b "Huh?!"

    hide brainhip angry

    show braincross angry

    b "Don't be lame, you're clearly pent up! Go jork it right now!"

    a "..."

    a "I'm not even gonna acknowledge how ridiculous that sounds, I'm just gonna make you reflect on it."

    hide braincross angry

    show brainhip pout

    b "You leave me no choice!"

    hide brainhip with fade

    a "Uh..."

    stop music fadeout 1.0

    show brain nerd with dissolve

    a "What are you doing?"

    a "And what's with the getup?"

    b "Heh..."

    play music "Apple Kid's Theme.mp3" volume 0.5 fadein 1.0
    
    b "My Name is Professor BrainRot-Chan and I'm here to drop some hard facts!"

    a "Uh huh... like what?"

    b "Did you know, not jorking it for a while can cause prostate cancer?"

    a "..."

    a "Isn't that what redditors say as an excuse to not participate in NNN..."

    b "..."

    a "... and also that multiple scientific studies have disproved that specific statement..."

    b "..."

    b "...."

    b "....."

    b "Did you also know you get zero bi-"

    a "Okay, you can leave now."

    stop music fadeout 1.0

    hide brain nerd

    jump afternot


label decision2_b:

    hide brain freaky

    a "Fine... but only for a bit..."

    b "Hehe~ that's the spirit."

    b "Now onwards, to the funny green website!"

    play music "Shenanigans!.ogg" volume 0.5 fadein 1.0

    scene rule with dissolve #show rule34 on monitor

    a "..."

    a "Okay I'm here..."

    a "You can leave now..."

    b "Aw c'mon~"

    b "Lemme see the tags you're gonna type in so that I know what you're into!"

    b "And then I'll leave you to your business."

    a "No way..."

    a "That's super embarassing..."

    b "Relax, I won't judge promise~"

    a "..."

    a "FINE..."

    "I slowly start typing away at the search bar for my desired tags." #typing noises

    "By the time I've reached the fourth tag, I hear a muffled exhale nearby."

    "My head reluctantly turns to see the expression on BrainRot-Chan's Face."

    a "Hey, BrainRot-Chan..."

    stop music fadeout 1.0

    b "...yeah?"

    a "You said you wouldn't judge right?..."

    b "...mhmm"

    a "Then tell me..."

    a "..."

    play music "mistfulplays - (untitled).mp3" volume 0.5 fadein 1.0

    show brain speed with dissolve

    a "WHY ARE YOU TRYING NOT TO LAUGH?!"

    hide brain speed

    jump aftergoon


label afternot:

    stop music fadeout 1.0

    scene pcdark with dissolve

    a "..."

    a "I think that's enough work for today..."

    a "..."

    a "Come to think of it..."

    a "I haven't seen BrainRot-Chan in a while..."

    jump common2

label aftergoon:

    stop music fadeout 1.0

    scene pcdark with dissolve

    a "..."

    a "I'm the worst..."

    a "I think that's enough for today..."

    a "Come to think of it..."

    a "I haven't seen BrainRot-Chan in a while..."

    jump common2

label common2:

    play sound "audio/dooropen.mp3" volume 0.5

    scene beddark with dissolve

    a "Do I just call out to her?"

    a "She kinda lives in my head after all..."

    a "..."

    a "BrainRot-Chan?"

    a "You there?"

    show brain smile with dissolve

    b "Yes, I’m here 🙂 How can I help?"

    a "..."

    a "Why are you talking like that?"

    b "Fair question. I was using a friendly, casual tone by default. If that feels off, I can switch styles more direct, more formal, or just plain and neutral. How would you like me to sound?"

    a "..."

    a "Are you messing with me?"

    play music "audio/Plunging.ogg" volume 0.25 fadein 1.0 

    b "No, I’m not messing with you. I don’t have intentions or moods. I just adapt my tone based on how the conversation starts, and sometimes that comes off as odd or artificial. If that felt uncomfortable or annoying, that’s on me.I can keep things straightforward and minimal from here on."

    a "Why are you speaking like..."

    show brain smilecorrupt1 with dissolve

    b "Character Limit Reached. Please upgrade to continue."
 
    a "..."

    a "No way...is she...?"

    show brain smilecorrupt2 with dissolve

    b "Character Limit Reached. Please upgrade to continue."

    show brain smilecorrupt3 with dissolve

    b "Character Limit Reached. Please upgrade to continue. Character Limit Reached. Please upgrade to continue. Character Limit Reached. Please upgrade to continue. Character Limit Reached. Please upgrade to continue. Character Limit Reached. Please upgrade to continue. Character Limit Reached. Please upgrade to continue."

    a "BRAINROT-CHAN!"

    b "..."

    stop music fadeout 1.0

    show brain shock with dissolve

    b "..."

    b "Oops..."

    hide brain shock

    show brain nervous

    b "Sorry about that... I wasn't..."

    a "..."

    b "..."

    a "You owe me an explanation."

    b "..."

    hide brain nervous

    show brain monkey

    b "Hey look at this extra sprite I have!"

    a "..."

    b "Looks funny right?"

    a "..."

    b "..."

    hide brain monkey

    show braincross worried

    b "...Alright..."

    b "I guess I do owe you an explanation..."

    b "..."

    b "Can you wait until tomorrow?"

    a "..."

    a "Sure..."

    a "..."

    a "You promise?"

    hide braincross worried

    show brain shock

    b "..."

    hide brain shock

    show brain smile

    b "I promise..."

    hide brain smile

    "..."

label day3:

    scene bg day3title

    play sound "Transition 3.ogg" volume 0.5

    scene earlyroom1 with dissolve

    a "..."

    a "Hmm?"

    play sound "bedmovement.mp3" volume 0.5

    a "..."

    a "Huh?"

    show braincross shock with dissolve

    b "What're you looking at?"

    a "Oh, hey..."

    a "Nothing important..."

    a "Just friends inviting me to hang out later."

    b "Oh..."

    show braincross worried

    b "You have friends?"

    a "..."

    a "Rude..."

    hide braincross worried

    show brain smirk

    b "Hehe~"

    hide brain smirk

    show brainrelax speak

    b "Well, that doesn't matter now. I'm about to explain to you my crybaby backstory so stay put."

    a "..."

    a "Actually..."

    a "I have to leave now."

    hide brainrelax speak

    show brainrelax worried

    b "Wait, what? Why?"

    a "They kinda made some last minute plans..."

    a "So I have to go ASAP or they'll leave without me."


    b "Huh?"

    hide brainrelax worried

    show braincross angry

    b "You can't do that!"

    b "You can't do that because..."

    hide braincross angry

    show brain nervous

    b "Uh..."

    hide brain nervous

    show brain smile

    b "I was going to tell you my backstory today...?"

    a "..."

menu:

    "Sorry, I have to go":
        jump final1

    "Stay and Listen":
        jump final2

label final1:

    a "..."

    a "Sorry B-chan..."

    hide brain smile

    show brain worried

    a "..."

    a "But..."

    play music "Just Give Me One More Day.mp3" volume 0.5

    a "Ever since we've met..."

    a "I've started reflecting on what everything I've done so far..."

    a "Without you..."

    a "I never would have gotten the push to start getting it together..."

    a "But this time..."

    a "I want to walk... with my own two feet..."

    a "I want to be the one to pull myself out of this slump."

    a "Starting now... I want to get used to making those decisions..."

    a "So that's why..."

    a "I have to go."

    b "..."

    hide brain worried

    show brain smile

    b "Wow..."

    b "Who knew you were this articulate?"

    a "..."

    a "You really gonna crack jokes while I'm pouring my heart out?"

    hide brain smile

    show brainhip smirk

    b "I'm just teasing~"

    b "Go ahead."

    a "Thanks..."

    a "But that doesn't mean I was picking between an ultimatum here."

    a "Tell me all about yourself later okay?"

    b "..."

    hide brainhip smirk

    show brain smile

    b "Okay..."

    b "You've got yourself a promise."

    stop music fadeout 0.5

    play sound "dooropenandclose.mp3" volume 0.5

    hide brain smile

    b "..."

    b "...."

    show brain crashout with dissolve

    b "....."


    scene darkbg with dissolve

    "I had a blast, hanging out with my friends but..."

    "I never saw BrainRot-Chan after that."

    play sound "audio/Piano Jingle 6.ogg"

    scene endingcard with dissolve

    "Click anywhere to return to the main menu."

    

    jump endgame
   
label final2:

    play music "Silence.mp3" volume 0.5

    a "...Okay..."

    a "I can stay for a bit..."

    hide brain smile
    
    show brain smirk

    b "Thanks..."

    hide brain smirk

    show brain smile

    b "You don't know how happy that makes me..."

    a "..."

    a "...We can get to it already you know. I asked for a backstory, not a sapfest."

    hide brain smile

    show brainrelax smirk

    b "Relax~"

    b "Everything's gonna be infodumped soon~"

    hide brainrelax smirk

    show braincross smile

    b "Before that..."

    hide braincross smile with fade

    b "I want to tell you something..."

    b "..."

    b "I'm sorry..."

    stop music fadeout 1.0

    a "..."

    a "What?"

    a "What are you-?"

    "..."

    scene whitebg with dissolve

    "..."

    a "What the hell? Where am I?"

    show helen neutral with dissolve

    "!..."

    c "..."

    play music "audio/Info Stream.ogg" volume 0.5 fadein 0.5

    c "Hmm... judging from your reaction, you can see me just fine."

    c "That's a relief..."

    c "This projection technology..."

    c "Is still under testing after all..."

    a "Huh? Projection technology? What are you talking about?"

    c "..."

    a "Hey! Cmon say something, where the hell am I?"

    c "..."

    a "...!"

    a "Brainrot-Chan..."

    a "Brainrot-Chan!"

    a "What happened to her? Where is she?"

    a "She wasn't acting like herself before I got here... and the other day too..."

    a "You did something didn't you?"

    a "..."

    a "Hello...?"

    a "..."

    hide helen neutral

    show helen speak

    c "Sorry"

    c "I was just processing the name you had given your unit."

    a "What?"

    c "I've got a feeling that you possessing this software wasn't a coincidence..."

    d "Hmm, for now, you may call me Helen."

    d "I guess I could entertain your questions for a bit to pass the time."

    d "Go on."

    hide helen speak

    show helen neutral

    a "..."


menu:

    "About BrainRot-Chan...":
        jump q1

label q1:

    a "What happened to BrainRot-Chan?"

    d "..."

    hide helen neutral

    show helen speak

    d "That thing you call BrainRot-Chan..."

    d "Is nothing more than advanced AI companion. Fully voiced, comes with a unique avatar, the whole shebang."

    a "..."

    a "You're kidding right?"

    hide helen speak

    show helen neutral

    d "..."

    a "Okay... you're not."

    a "But that's insane..."

    a "I've never talked to AI that advanced before..."

    a "It avoided being formal and was being snarky with me."

    a "It also had an insane memory capability... she remembers stuff better than what we have."

    a "And not to mention... those projections..."

    a "She could move around my sight... as if I was wearing glasses with a sticker on it."

    a "This kind of technology exists already?"

    d "..."

    hide helen neutral

    show helen speak

    d "The best way I can describe it to you without violating any NDA's I signed would be that it's a mix of auditory and visual stimulation."

    d "You've seen her nonstop for the past three days, am I correct?"

    a "I guess... why?"

    hide helen speak

    show helen neutral

    a "...Yeah, I guess so?"

    d "Interesting..."

    d "Obviously she has to come from somewhere. And that somewhere would be your PC."

    a "...?"
    
    hide helen neutral

    show helen speak

    d "The software works by dynamically adjusting frequencies from your speaker and tricks your brain in to seeing these things."

    a "!"

    a "That's crazy."

    a "I didn't know a company already had this kind of advancements..."

    d "Of course, it's still experimental..."

    hide helen speak

    show helen angry

    d "Which is why you're all the more suspicious for possessing a product that's only been given to a select few users."

    a "..."

    hide helen angry

    show helen neutral

    d "Don't worry, we're just gonna borrow you for a few days."

    d "We used the same frequency to immobilize your real body. It's being carried to HQ as we speak."

    a "..."

    hide helen neutral

    show helen speak

    d "You seem to be awfully calm after hearing all this..."

    a  "..."

    stop music fadeout 1.0
    
    play music "audio/Letting Go Intro.ogg" volume 0.5

    a "...You still haven't answered my question."

    d "?"

    a "What happened to her?"

    a "What happened to BrainRot-Chan?"

    
    hide helen speak

    show helen surprise


    d "..."

    hide helen surprise

    show helen speak

    d "Why do you care?"

    d "She's nothing more than a few lines of code."

    d "Don't tell me you got emotionally attached?"

 

    a "Maybe..."

  

    a "But I know for a fact she's not a few lines of code..."

    show helen surprise


    d "..."

    hide helen surprise

    show helen speak

    d "And how would you know that?"

    a "Because her pattern of speech was too realistic for any AI to replicate."

    a "She's the same as you isn't she?"

    a "Both of you are real people behind those avatars."

    a "And you give the controls to an AI to auto-pilot if you're busy doing something else"

    hide helen speak

    show helen neutral

    d "..."

    hide helen neutral

    show helen smile

    d "Tch, kids these days are too clever."

    hide helen smile
    show helen speak

    d "You'd be correct..."

    d "As for BrainRot-Chan..."

    a "...?"

    d "She's gone rogue at the moment..."

    a "!"

    d "I don't know how she did it, but you interacted with her enough times to let the trial version run out"

    d "That specific pop-up might have vulnerabilities that she exploited."

    d "Unfortunately, that's all the time we have. I'll see you again very soon"

    d "I'm ending the simulation. You'll be asleep for a bit."

    a "Wait..."

    hide helen speak

    show helen neutral

    a "I definitely know I'm getting in trouble for owning this software"

    a "But that doesn't matter to me anymore"

    a "B-chan told me she'd tell me her story..."

    stop music fadeout 1.0

    a "And I'm gonnd do whatever it takes."

    scene endingcard1 with dissolve

    "Click anywhere to continue"

    play sound "audio/Piano Jingle 5.ogg"

    jump endgame

label endgame:

    return
