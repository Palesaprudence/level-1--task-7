#pseudocode:
#ask for thr user's age and convert the input to an integer and store it in a variable called age
#ifthe age is greater than 100, print "Sorry, you're dead"
#if the user age is 65 or older, print "Enjoy your retirement!"
#if the user age is 40 or over, print "You're over the hill"
# if the age is 21, print "Congrats on your 21st!"
#if the age is under 13, print "You qualify for the kiddie discount."
# print "Age is but a number."
age= int(input("Please enter your age:"))
if age > 100:
    print("Sorry, youre dead.")
elif age>=65:
    print("Enjoy your retirement!")
elif age>=40:
    print("Your'e over the hill.")
elif age== 21:
    print("Congratson your 21st!")
elif age< 13: 
    print("You qualify for thr kiddie discount.")
else: 
    print("Age is but a numver")