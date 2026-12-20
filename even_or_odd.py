"""
Even or odd checker
Author: Chelsea Gallagher

This program creates a list of 15 numbers, uses a for loop to go
through each number in the list, and prints whether each number
is even or odd (for example, "1 is odd" and "2 is even").
"""

# numbers - a list that holds the 15 numbers the program will check
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# number - the loop variable; it holds the current number from the list
# each time the for loop repeats
for number in numbers:
    # A number is even if dividing it by 2 leaves a remainder of 0
    if (number % 2 == 0):
        # str(number) converts the number to text so it can be joined
        # with the words in the print statement
        print(str(number) + " is even")
    else:
        # Any number with a remainder is odd
        print(str(number) + " is odd")
