"""""""""
EXERCISE 1
width = int(input("enter width: "))
length = int(input("enter length: "))

Area = width * length

print("The area of the rectangle is: ", Area )
"""
""""""""""
EXERCISE 2
item = str(input("what item would you like to buy?\n"))
price = float(input("What's the price?\n"))
quantity = int(input("How many would you like?\n"))

sum = price * quantity

print("Item: ", item)
print("Price: ", price)
print("Quantity: ", quantity)
print("Total price is: ", sum)
print("Thankyou for shopping :)")
"""

"""EXERCISE 3
name = input("what is your name? ")
isNameCheck = bool(name)
if isNameCheck:
    print(f"hi {name}!")
    print("You are invited!!!")
else:
    print("no name entered")
"""

"""EXERCISE 4"""
age = int(input("age: "))
isStudent = input("are you student y or n? ")

if age <= 12 and isStudent == "y":
    print("Your a child and a student")
elif age >= 13 and age <= 19 and isStudent == "y":
    print("your a teenager and a student")
elif age <= 12 and not isStudent == "y":
    print("your a child but not a student")
elif age >= 13 and age <= 19 and not isStudent =="y":
    print("your a teenager but not a student")
else:
    print("your and adult")
