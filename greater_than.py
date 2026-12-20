"""
Greater than: a function that compares two numbers
Author: Chelsea Gallagher
"""

def greater_than(x, y):
    if x > y:
        return True
    else:
        return False

# main section
a = 10
b = 6
result = greater_than(a, b)
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))
