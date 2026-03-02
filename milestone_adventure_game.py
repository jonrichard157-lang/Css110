# Adventure Game - Fully Nested Version
print("Welcome to the Adventure Game!")

# FIRST LEVEL
choice_1 = input(
    "You are lost in a dark forest. You see three possible paths.\n"
    "Do you want to follow the EERIE SOUNDS, walk toward the LIGHTS, or REST for a moment? "
).strip().upper()

if choice_1 == "EERIE SOUNDS":
    # SECOND LEVEL
    choice_2 = input(
        "You follow the eerie sounds and reach a river.\n"
        "Do you want to USE a boat or SWIM across the river? "
    ).strip().upper()

    if choice_2 == "USE":
        # THIRD LEVEL
        choice_3 = input(
            "You cross the river safely and see two paths.\n"
            "Do you go to the VILLAGE or go DEEPER into the forest? "
        ).strip().upper()

        if choice_3 == "VILLAGE":
            print("You reach the village and find help. You escape the forest. YOU WIN!")
        elif choice_3 == "DEEPER":
            print("You get lost deep in the forest and cannot escape. GAME OVER.")
        else:
            print("Invalid choice. GAME OVER.")

    elif choice_2 == "SWIM":
        # THIRD LEVEL
        choice_3 = input(
            "The current is strong.\n"
            "Do you HOLD onto a log or LET go and float? "
        ).strip().upper()

        if choice_3 == "HOLD":
            print("You survive and find your way out. YOU WIN!")
        elif choice_3 == "LET":
            print("You are swept away by the river. GAME OVER.")
        else:
            print("Invalid choice. GAME OVER.")

    else:
        print("Invalid choice. GAME OVER.")

elif choice_1 == "LIGHTS":
    # SECOND LEVEL
    choice_2 = input(
        "You walk toward the lights and see a house.\n"
        "Do you KNOCK on the door or WAIT outside? "
    ).strip().upper()

    if choice_2 == "KNOCK":
        # THIRD LEVEL
        choice_3 = input(
            "A family opens the door and offers help.\n"
            "Do you STAY the night or LEAVE immediately? "
        ).strip().upper()

        if choice_3 == "STAY":
            print("They help you in the morning. You escape safely. YOU WIN!")
        elif choice_3 == "LEAVE":
            print("You get lost again in the dark. GAME OVER.")
        else:
            print("Invalid choice. GAME OVER.")

    elif choice_2 == "WAIT":
        # THIRD LEVEL
        choice_3 = input(
            "No one comes outside.\n"
            "Do you FOLLOW the road or RETURN to the forest? "
        ).strip().upper()

        if choice_3 == "FOLLOW":
            print("The road leads you out of the forest. YOU WIN!")
        elif choice_3 == "RETURN":
            print("You are lost again. GAME OVER.")
        else:
            print("Invalid choice. GAME OVER.")

    else:
        print("Invalid choice. GAME OVER.")

elif choice_1 == "REST":
    # SECOND LEVEL
    choice_2 = input(
        "While resting, you hear noises.\n"
        "Do you RUN, HIDE, or CALL for help? "
    ).strip().upper()

    if choice_2 == "RUN":
        # THIRD LEVEL
        choice_3 = input(
            "You run until you reach a road.\n"
            "Do you WALK along the road or HITCHHIKE? "
        ).strip().upper()

        if choice_3 == "WALK":
            print("You safely leave the forest. YOU WIN!")
        elif choice_3 == "HITCHHIKE":
            print("A driver helps you escape. YOU WIN!")
        else:
            print("Invalid choice. GAME OVER.")

    elif choice_2 == "HIDE":
        print("A wild animal finds you. GAME OVER.")

    elif choice_2 == "CALL":
        print("A ranger hears you and rescues you. YOU WIN!")

    else:
        print("Invalid choice. GAME OVER.")

else:
    print("Invalid choice. GAME OVER.")
# End of the Adventure Game