import os
import time

def title_screen():
    print("""
████████╗██╗  ██╗███████╗    ██╗   ██╗ ██████╗ ██╗ ██████╗███████╗
╚══██╔══╝██║  ██║██╔════╝    ██║   ██║██╔═══██╗██║██╔════╝██╔════╝
   ██║   ███████║█████╗      ██║   ██║██║   ██║██║██║     █████╗  
   ██║   ██╔══██║██╔══╝      ╚██╗ ██╔╝██║   ██║██║██║     ██╔══╝  
   ██║   ██║  ██║███████╗      ╚████╔╝ ╚██████╔╝██║╚██████╗███████╗
   ╚═╝   ╚═╝  ╚═╝╚══════╝       ╚═══╝   ╚═════╝ ╚═╝ ╚═════╝╚══════╝
""")
    time.sleep(5)

title_screen()

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

clear_screen()
name = input("What is your first name? ✍️ ")
clear_screen()

def playagain():
    while True:
        print("""
                        ██████╗  █████╗ ███╗   ███╗███████╗     ██████╗ ██╗   ██╗███████╗██████╗ 
                        ██╔════╝ ██╔══██╗████╗ ████║██╔════╝    ██╔═══██╗██║   ██║██╔════╝██╔══██╗
                        ██║  ███╗███████║██╔████╔██║█████╗      ██║   ██║██║   ██║█████╗  ██████╔╝
                        ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝      ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
                        ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗    ╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
                        ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝     ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝
                        
You have reached an ending. 🌙 
                        """)
        choice = input("Would you like to play again? (yes or no): ").lower()
        if choice == 'yes':
            wake_up()
        elif choice == 'no':
            print("Thanks for playing! 👍")
            break
        else:
            print("\nNot a valid answer. Please type 'yes' or 'no'. 🚫\n")

def wake_up():
    clear_screen()
    print("\nYou wake up, and the brightness from the white room stuns you for a moment... 🌅")
    time.sleep(2)
    print("Your eyes water, and for a second, nothing makes sense. 😵\n")
    time.sleep(1.5)
    print("After blinking several times, you begin to regain focus. 👁️")
    time.sleep(1.5)
    print("A tall, lanky man enters — his strange hairstyle almost defies gravity. 💇‍♂️\n")
    time.sleep(2)
    print('"You may be confused," he says slowly, "but it will all make sense soon. Take a moment to recuperate, then meet back with me." 🕰️\n')
    time.sleep(2)

    initial_choice = input("Do you:\n1. Get water 💧\n2. Wash your face 🚿\n")
    clear_screen()

    print("You return to the mysterious man. Surprisingly, he repeats the same words, tone and all. 🌀\n")
    time.sleep(2)
    print("You ask him why, but he looks puzzled, as if he hasn’t noticed. 🤔\n")
    time.sleep(1.5)
    print("Stepping outside, you realize you haven’t been to work in over a week. Did anyone notice? 🏢\n")
    time.sleep(2)

    work_choice = input("Do you:\n1. Go back inside to talk to the man 🧍‍♂️\n2. Go to work and explain to your boss 💼\n")
    clear_screen()

    if work_choice == "1":
        apartment()
    elif work_choice == "2":
        work()
    else:
        print("\nNot a valid choice. Restarting... 🔄\n")
        time.sleep(1.5)
        wake_up()


def work():
    clear_screen()
    print("You drive to work. The office feels unusually silent when you enter. 🚗\n")
    time.sleep(1.5)
    print("Jack, your coworker, breaks the tension. “Where’ve you been?” he asks nervously. 😬\n")
    time.sleep(1.5)
    print("You try to explain, but the words stumble over themselves. 🗣️\n")
    time.sleep(1.5)
    print("You see your boss’s office door ahead — just a few steps away. 🚪\n")
    time.sleep(1)

    at_work_choice = input("Do you:\n1. Knock 👊\n2. Go straight to your shift 🕓\n")
    clear_screen()

    if at_work_choice == "1":
        boss_forgives()
    elif at_work_choice == "2":
        boss_angry()
    else:
        print("\nNot a valid choice. ⚠️\n")
        time.sleep(1)
        work()

def boss_forgives():
    clear_screen()
    print(f'You knock softly. Your boss opens the door, surprised but calm. 🪟\n')
    time.sleep(1.5)
    print(f'After hearing your story, he sighs. "{name}, you’ve been through a lot. Take the rest of the day off. We’ll talk later." 😌\n')
    time.sleep(2)
    print("You nod, relieved. The sunlight feels warmer than usual as you leave, though a strange unease lingers. 🌤️\n")
    time.sleep(2)
    
    boss_forgives_choice = input("Do you:\n1. Go get something to eat 🍗\n2. Go to the park 🌳\n")
    clear_screen()
    
    if boss_forgives_choice == "1":
        resturant()
    elif boss_forgives_choice == "2":
        park_1()
    else:
        print("\nNot a valid choice. 🚫\n")
        time.sleep(1)
        boss_forgives()

def boss_angry():
    clear_screen()
    boss_angry_choice = input(f'"{name}, in my office — now!" 😡\n\nYou get chewed out despite your explanation.\n'
                              "Frustrated, you storm out and decide to go to...\n\n1. Your home 🏠\n2. The park 🌲\n")
    clear_screen()

    if boss_angry_choice == "1":
        car_crash_ending()
    elif boss_angry_choice == "2":
        park_1()
    else:
        print("\nNot a valid choice. ⚠️\n")
        time.sleep(1)
        boss_angry()

def car_crash_ending():
    clear_screen()
    print("Anger fuels your speed through the streets. 🚗💨\n")
    time.sleep(2)
    print("Red light blurs past. Tires screech. Then everything goes white. 💥\n")
    time.sleep(2)
    print("The truck was there all along. You never saw it coming. 🕳️\n")
    time.sleep(1.5)
    return playagain()

def park_1():
    clear_screen()
    print("I storm out of work, hands shaking. The park is quiet, almost too quiet. 🌳\n")
    time.sleep(2)
    print("Sunlight filters through the leaves. For a moment, it’s peaceful. Then I hear it — a soft voice. 🌬️\n")
    time.sleep(2)
    print('"You shouldn’t be here..." I look around. No one. "You know what you did..." 👻\n')
    time.sleep(2)

    park_1_choice = input("Do you:\n1. Ignore the voices 🙉\n2. Listen to them 👂\n")
    clear_screen()

    if park_1_choice == "1":
        ignore_secret_ending_1()
    elif park_1_choice == "2":
        Voice_monologue_2()
    else:
        print("\nNot a valid choice. 🚫\n")
        time.sleep(1)
        park_1()

def ignore_secret_ending_1():
    clear_screen()
    print('"I know you don’t remember," the voice murmurs. "But you can try to forget." 🌫️\n')
    time.sleep(2)
    print("You walk faster, trying to block it out. The laughter fades, replaced by silence heavy with meaning. 🤫\n")
    time.sleep(2)

    choice = input("Do you:\n1. Keep ignoring them 🚶‍♂️\n2. Listen 🌀\n")
    clear_screen()

    if choice == "1":
        almost_secret_ending()
    elif choice == "2":
        Voice_monologue_1()
    else:
        print("\nNot a valid choice. ⚠️\n")
        time.sleep(1)
        ignore_secret_ending_1()

def almost_secret_ending():
    clear_screen()
    print("The world hums softly — voices like static between stars. ✨\n")
    time.sleep(2)
    print('"They’ll ask again soon," one says. "What are we made of?" Another laughs. "Tell them what the dark really is." 🌑\n')
    time.sleep(3)

    choice = input("Do you:\n1. Wait for them to continue 🕰️\n2. Interrupt them 💬\n")
    clear_screen()

    if choice == "1":
        secret_ending()
    elif choice == "2":
        nuetral_ending()
    else:
        print("\nNot a valid choice. ⚠️\n")
        time.sleep(1)
        almost_secret_ending()

def secret_ending():
    clear_screen()
    print("The voices twist into shapes that think. Symbols burn behind my eyes. 🔥\n")
    time.sleep(2)
    print('"To understand," they whisper, "is to end." 🌀\n')
    time.sleep(1.5)
    print('I whisper back, "Then end me." 💀\n')
    time.sleep(1.5)
    print("Light folds inward, and I become thought — endless and silent. 🌌\n")
    time.sleep(2)
    return playagain()

def nuetral_ending():
    clear_screen()
    print('"Do you want to know?" they ask. 🗣️\n')
    time.sleep(1.5)
    print('I pause, then say, "No." The voices fade — like dust in sunlight. ☀️\n')
    time.sleep(2)
    print("For the first time, I feel nothing. And that feels like peace. 🕊️\n")
    time.sleep(2)
    return playagain()

def Voice_monologue_1():
    clear_screen()
    print('"You know what happened," the voice says. 🔊\n')
    time.sleep(1.5)
    print('"No," I whisper, trembling. "I don’t remember." 😨\n')
    time.sleep(1.5)
    print('"You do," it replies. "You just don’t want to." 👁️‍🗨️\n')
    time.sleep(2)

    choice = input("Do you:\n1. Ignore it 🙈\n2. Argue 😠\n")
    clear_screen()

    if choice == "1":
        nuetral_ending()
    elif choice == "2":
        bad_ending()
    else:
        print("\nNot a valid choice. 🚫\n")
        time.sleep(1)
        Voice_monologue_1()

def Voice_monologue_2():
    clear_screen()
    print('"You shouldn’t have come," the voice murmurs. 😶‍🌫️\n')
    time.sleep(2)
    print('"But you did. And now you’ll remember everything we took." 🌀\n')
    time.sleep(2)
    print("The air feels heavy. I close my eyes — and see nothing, only endless light. 💡\n")
    time.sleep(2)
    
    Voice_monologue_2_choice = input("Do you: \n1. ignore 🙉 \n2. listen 👂\n")
    
    if Voice_monologue_2_choice == "1":
        nuetral_ending()
    elif Voice_monologue_2_choice == "2":
        bad_ending()
    else:
        print("\nNot a valid choice. 🚫\n")
        time.sleep(1)
        Voice_monologue_1()

def bad_ending():
    clear_screen()
    print("The voices consume everything — my thoughts, my will, my self. 🕳️\n")
    time.sleep(2)
    print("When I open my eyes again, I’m somewhere white and quiet. 🏥\n")
    time.sleep(2)
    print("The lights hum, and the whispers never stop. 🔁\n")
    time.sleep(2)
    return playagain()

def apartment():
    clear_screen()
    print("You turn back toward the man’s room — then freeze. ❄️\n")
    time.sleep(2)
    print("The sound of shattering glass echoes. Inside, the window is broken. 💥\n")
    time.sleep(2)
    print('It reads: “PARK.” 📝\n')
    time.sleep(1.5)
    print("You glance at the clock. It’s late. You haven’t been to work in a week. ⏰\n")
    time.sleep(1.5)

    choice = input("Do you:\n1. Go to work 💼\n2. Skip work 😴\n")
    clear_screen()

    if choice == "1":
        work()
    elif choice == "2":
        apartment_2()
    else:
        print("\nNot a valid choice. ⚠️\n")
        apartment()

def apartment_2():
    clear_screen()
    print("You stay home for hours. Hunger creeps in. You crave chicken — but the word “PARK” echoes in your head. 🍗🌀\n")
    time.sleep(2)

    choice = input("Do you:\n1. Go to the park 🌳\n2. Go to a restaurant 🍽️\n")
    clear_screen()

    if choice == "1":
        park_2()
    elif choice == "2":
        resturant()
    else:
        print("\nNot a valid choice. ⚠️\n")
        time.sleep(1)
        apartment_2()

def resturant():
    clear_screen()
    print("You grab some chicken at a small restaurant. The aroma calms you, yet “PARK” keeps replaying in your mind. 🍴\n")
    time.sleep(2)

    choice = input("Do you:\n1. Go to the park 🌲\n2. Go home 🏠\n")
    clear_screen()

    if choice == "1":
        park_3()
    elif choice == "2":
        nothing_to_do_with_the_voices_ending()
    else:
        print("\nNot a valid choice. ⚠️\n")
        time.sleep(1)
        resturant()

def park_2():
    clear_screen()
    print("The park is too quiet. The air feels thick, as if the world is holding its breath. 🌫️\n")
    time.sleep(2)
    print('"You came anyway," the voice sighs. "Always curious, always forgetting." 🕯️\n')
    time.sleep(2)

    choice = input("Do you:\n1. Sit on the bench and listen 🪑\n2. Walk away 🚶‍♀️\n")
    clear_screen()

    if choice == "1":
        Voice_monologue_1()
    elif choice == "2":
        nuetral_ending()
    else:
        print("\nNot a valid choice. ⚠️\n")
        park_2()

def park_3():
    clear_screen()
    print("You walk to the park with your food. The sun dips low. Each bite tastes like a memory — familiar but distant. 🌇\n")
    time.sleep(2)
    print('"Even now, you feed the silence," a whisper says. You drop the food, suddenly full. 🍃\n')
    time.sleep(2)

    choice = input("Do you:\n1. Respond to the voice 🗣️\n2. Ignore it 🙈\n")
    clear_screen()

    if choice == "1":
        Voice_monologue_2()
    elif choice == "2":
        nothing_to_do_with_the_voices_ending()
    else:
        print("\nNot a valid choice. ⚠️\n")
        park_3()

def nothing_to_do_with_the_voices_ending():
    clear_screen()
    print("You finish eating and sit in silence. The wind moves gently through the trees. 🍃\n")
    time.sleep(2)
    print("For the first time, no one speaks — not even the voices. 🤫\n")
    time.sleep(2)
    print("You get up, toss the napkin into the trash, and walk home. There’s nothing more to say — and that’s enough. 🏠✨\n")
    time.sleep(2)
    return playagain()

wake_up()
