#ask to user for their grade
grade = float(input("what is the grade percentage you received? "))
letter_grade = ""
#figure out the letter grade based on the number grade
if grade >= 90:
    letter_grade ="A"
elif grade >= 80:
    letter_grade ="B"
elif grade >= 70:
    letter_grade ="C"
elif grade >= 60:
    letter_grade ="D"
else:
    print ("The grade is an F")

#get the last digit of the grade

last_digit = grade % 10

sign =""

#determine if we need to add a + or - to the letter grade

if last_digit >= 7:
     sign = "+"
elif last_digit <= 3:
        sign = "-"
else:
        sign = ""



# display the letter grade to the user

print (f"your letter grade is:{letter_grade}{sign}")

if grade >= 70:
        print("congratulations, you passed!")
else:
        print("sorry, you did not pass, try again next time.")