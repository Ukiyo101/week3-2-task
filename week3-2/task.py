#Q-4
print("Welcome to Student Resource Portal!")
name = input("Enter your username: ")
password = input("Enter your password: ")

if name == "admin" and password == "ad123":
    print("Access granted: faculty dashboard")
elif name == "student" and password == "st2026":
    print("Access granted: Notes and practice questions")
else:
    print("Invalid credentials. Please try again")



#Q-5
print("Enter your traffic light colour red,yellow or green!")
light = input("Enter your traffic light colour: ").lower()

if light == "red":
    print("STOP!")
elif light == "yellow":
    print("WAIT!")
elif light == "green":
    print("GO!")
else:
    print("Invalid input!")



#Q-6
print("Please enter number 1-4 to know the season!")
seasons = {1:"spring", 2:"summer", 3:"autumn", 4: "winter"}
num = int(input("Enter number 1-4: "))

if num in seasons:
    print(seasons[num])
else:
    print("Unknown")



#Q-7
print("Welcome to Global IME loan Bank!")
age = int(input("Enter your age: "))
income = int(input("Enter your monthly income: "))
credit = int(input("Enter your credit score: "))

if age >= 21 and age <= 60 and income >= 30000 and credit >= 700:
    print("Bank loan approved!")
else:
    print("Not approved!")
    if age < 21 and age < 60:
        print("Age condtion failed!")
    if income < 30000:
        print("Income conditon failed!")
    if credit < 700:
        print("Credit score is low!")



#Q-8
print("WELCOME TO MOVIE TICKET BOOKING CENTER")
age = int(input("Enter your age: "))
if age < 12:
    print("Ticket is free!")
elif age > 60:
       print("You get a senior citizen discout, and the ticket costs Rs. 100")
else: 
    card = int(input("If you have membership card, TYPE-1 or else TYPE-2: "))
    if age >= 12 and age <= 60:
        if card == 1:
            print("Ticket costs Rs. 150")
        elif card == 2:
            print("Ticket costs Rs. 200")
        else:
            print("Invalid input")



#Q-9
salary = int(input("Enter your salary: "))
service = int(input("Enter your year of service: "))

if service < 5:
    print("Service year needs to be more than 5 for bonus")
elif service > 5:
    print(f"Your net bonus amount is Rs.{salary * 5 / 100}")



#Q-10
from math import pi
rad = float(input("Enter radius of your circle: "))

print(f"Area of the circle is {pi * rad ** 2}")



#Q-11
age = int(input("Enter your age: "))
gender = input("Enter your gender: ").upper()

if age >= 18 and age < 30:
    if gender == "M":
        print("Your wage/day is 700")
    elif gender == "F":
        print("Your wage/day is 750")
    else:
        print("Invalid gender role")
elif age >= 30 and age <=40:
    if gender == "M":
        print("Your wage/day is 800")
    elif gender == "F":
        print("Your wage/day is 850")
    else:
        print("Invalid gender role")
else:
    print("Invalid age!")



#Q-12
number = int(input("Enter your number: "))

if number % 3 == 0 and number % 5 == 0:
    print("Fizz Buzz")
elif number % 3 == 0 and number % 5 != 0:
    print("Fizz")
elif number % 5 == 0 and number % 3 != 0:
    print("Buzz")
elif number %3 != 0 and number % 5 != 0:
    print(f"Your entered value was {number}")



#Q-13
print("Welcome to utility company!")
usage = int(input("Enter your unit of electricity: "))

if usage < 100:
    print(f"The cost is Rs.{usage * 5}")
elif usage >= 100 and usage <= 300:
    if usage == 100:
        print(f"The total cost is Rs.{usage * 5}")
    elif usage > 100:
        print(f"The first 100 units cost is Rs.{100 * 5} and the next units total cost is Rs.{(usage-100)*8} ")
elif usage > 300 :
    print(f"Your first 100 and 200 units cost is 500 and 1600, your units cost after 300 unit is Rs.{(usage-300)*10}")



#Q-14
player1 = input("Player-1 : Enter Rock,Paper or Scissors: ").lower()
player2 = input("Player-2 : Enter Rock,Paper or Scissors: ").lower()
play = ["paper","rock","scissors"]

if player1 in play and player2 in play:
    if player1 == player2:
        print("Tie!")
    elif (player1 == "rock" and player2 == "paper") or (player1 == "paper" and player2 == "scissors") or (player1 == "scissors" and player2 == "rock"):
        print("player 2 wins!")
    else:
        print("Player 1 wins!")
else:
    print("Invalid input from player 1 or 2")



#Q-15
num = int(input("Enter a number: "))

if num <= 0:
    print("PLEASE ENTER NUMBER GREATER THAN 0!")
else:
    if num % 2 == 0:
        print("The given number is even!")
    else:
        print("The given number is odd!")



#Q-16
total_amount = int(input("Enter your purchase amount: "))
is_member = False

if total_amount <= 1000:
    print("Your total purchase amount needs to be more than Rs.1000 for discount!")
elif total_amount > 1000 and is_member:
    print(f"Your final amount after discount is Rs.{total_amount *( 1 - (20 / 100))}")
elif total_amount > 1000 and not(is_member):
    print(f"Your final amount after discount is Rs.{total_amount *( 1 - (10 / 100))}")



#Q-17
weight = float(input("Enter your earth weight: "))
planet_number = int(input("Enter your planet number from 1-7: "))
planet = {1:"Mercury", 2:"Venus", 3:"Mars", 4:"Jupiter", 5:"Saturn", 6:"Uranus", 7:"Neptune"}
relative_gravity = {1:0.38, 2:0.91, 3:0.38, 4:2.53, 5:1.07, 6:0.89, 7:1.14}

if planet_number in planet:
    print(f"Your final destination({planet[planet_number]}) weight is {weight * relative_gravity[planet_number]}")
if planet_number not in planet:
    print("Invalid planet number")



#Q-18
mark1 = int(input("Enter your computer system's marks: "))
mark2 = int(input("Enter your programming concept's marks: "))
mark3 = int(input("Enter your math's marks: "))
mark4 = int(input("Enter your GETS marks: "))

total_marks = mark1 + mark2 + mark3 + mark4
percent = (total_marks/400) * 100

print(f"Your total marks is {total_marks}")
print(f"Your percentage is {percent}")
if percent > 70:
    print("Your grade is Distinction")
elif percent > 60:
    print("Your grade is First distinction")
elif percent > 40:
    print("Your have Passed")
else:
    print("You have Failed")



#Q-19
balance = 5000
pin = 123
print("Welcome to Global IME Bank ATM")
is_valid = True
if is_valid:
    user_pin = int(input("Enter your Pin: "))
    if user_pin == pin:
        print(" 1.Withdraw \n 2.Check balance \n 3.Exit")
        choice = int(input("Enter your option from 1-3: "))
        if choice == 2:
            print(f"Your balance is {balance}")
        elif choice == 1:
            amount = int(input("Enter the amount you want to withdraw: "))

            if amount <= 5000 and amount > 0:
                balance -= amount
                print(f"Please collect your cash Rs.{amount}")
                print(f"Your new balance in Rs.{balance}")
            else:
                print("Error: Insufficient balance or invalid amount")
        elif choice == 3:
            print("Thank you for visting Global IME Bank ATM")
    elif user_pin != pin:
        print("Incorret PIN number")
else:
    print("Invalid Card")

#Q-20
print("Welcome to the magic forest!")

direction = int(input("(1) Press 1 to go North or 2 to go south: "))
if direction != 1 and direction != 2:
    print("Enter valid numbber 1 or 2!")
elif direction == 2:
    print("SOUTH.END")
else:
    way = int(input("(2) Enter 1 to cross the river and 2 to follow the path: "))
    if way != 1 and way != 2:
        print("Enter valid number 1 or 2")
    elif way == 1:
        print("CROSS THE RIVER.END")
    else:
        choose = int(input("(3) Enter 1 for fairy, 2 for ogre and 3 for elf: "))
        if choose != 1 and choose != 2 and choose != 3:
            print("Enter valid number 1 to 3")
        elif choose == 1 or choose == 2:
            print("INVALID CHOICE.END")
        else:
            print("YOU WIN!")



#Q-21
print("Welcome to the smart elevator")
floor = int(input("Enter your floor number: "))
if floor > 0 and floor <= 10:
    weight = int(input("Enter your weight: "))
    if weight > 500:
        door = int(input("Enter 1 to close door: "))
        if door == 1:
            print("Activating elevator motion!")
        else:
            print("Warning: close the door")
    else:
        print("Overweight: lift cannot move")
else:
    print("Invalid floor")