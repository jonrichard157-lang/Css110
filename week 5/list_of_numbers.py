numbers = []   

user_number = -1

while user_number != 0:

    #ask the user for a number

    user_number = int(input("please enter a number:"))
    #check the 0
    if user_number != 0:
    # put it into the list

     numbers.append(user_number)


sum = 0

for number in numbers:
    sum = sum + number

count = len(numbers)
average = sum / count

print (f"the sum is {sum}")
print (f"the average is {average}")