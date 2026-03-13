"""
PRAC 1
Number = -67
print("Positive" if Number > 0 else "Negative")
    """
""""""""""
prac 2
min = int(input("Enter a minimum value: "))
max = int(input("enter a maximum value: "))

currentValue = min if min < max else max 

print(f"current Value is {currentValue}")
"""
""""
prac 3 for length function
text = input("enter text: ")
result = len(text)
print(f"text length is {result}")
"""
""""
prac 4 for find
text = input("enter a text: ")
result = text.find("q")
print(result)
"""
"""""
prac 5 for reverse find 
text = input("enter a text: ")
resultOne = text.find("q")
resultTwo = text.rfind("q")
print(f"the index of resultone is {resultOne}, the index of the resulttwo is {resultTwo}")
"""

"""
text = input("enter a text: ")
result  = text.lower().find("g")
print(result)
"""

"""""
EXERCISE 1
user = input("enter your user: ")

if len(user)> 12:
    print("your user contains more than 12")
elif not user.find(" ") == -1:
    print("your user contains spaces")
elif not user.isalpha():
    print("your user contains digits")
else:
    print(f"welcome {user}")
    """
    
'''
    indexing
    
School = input("enter a school name: ")

char = School[25]
print(f"Character index is {char}")
'''
'''
 practice on [START : END]
School = input("enter a school name: ")
char = School[0:26] #from start to specific index
char = School[:26] #from start to specific index
char = School[26:] #from specific index to end 
char = School[-2] #reverse find
print(f"Character index is {char}")
'''
'''
PRACTICE ON [START: END : STEP]
School = input("enter a school name: ")

char = School[::2] #jumps every 2 strings (steps on characters)
print(f"Character index is {char}")
'''

'''
EXERCISE 2 
CC="1267-2546-7674-9672"
CX ="XXXX-XXXX-XXXX-9672"
print(CX)
CN = CC[::-1]
print(CN)
'''
# Original list
shuffle = [5, 7, 10, 1, 2, 4, 9, 8, 3, 6]

print("Shuffle list:", shuffle)

# Sorting using loops (Bubble Sort)
n = len(shuffle)

for i in range(n):
    for j in range(0, n - i - 1):
        if shuffle[j] > shuffle[j + 1]:
            # Swap values
            temp = shuffle[j]
            shuffle[j] = shuffle[j + 1]
            shuffle[j + 1] = temp

print("Sorted list:", shuffle)