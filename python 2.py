import random

def random_number():
    min_val = int(input("Enter the minimum value: "))
    max_val = int(input("Enter the maximum value: "))
    number = random.randint(min_val, max_val)
    print("Random number:", number)
    return number

random_number()
