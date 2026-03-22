print("please enter the following:")

adjective = input("adjective:")
animal = input("animal:")
verb = input("verb:")
exclamation = input("exclamation:")
verb2 = input("verb:")
verb3 = input("verb:")

exclamation = exclamation.capitalize()

print("\nYour story is:\n")

story =  (
    "The other day, I was really in trouble. It all started when I saw a very"
f"{adjective} {animal} {verb} down the hallway. "
f"\"{exclamation}!\" I yelled. But all"
f" I could think to do was to {verb2} over and over. Miraculously,"
f" that caused it to stop, but not before it tried to {verb3}"
" right in front of my family"
)

print(story)