#Method 1: Using if-elif-else statements to determine ticket price based on age
print("Using if-elif-else statements:")
prompt = "\nEnter your age or 'q' to quit: "
prompt += "\nAge: "
age = input(prompt)
while age != 'q':
    age = int(age)
    if age < 3:
        print("Your ticket is free!")
    elif age < 12:
        print("Your ticket is $10.")
    else:
        print("Your ticket is $15.")
    age = input(prompt)

#Method 2: Using a flag (an active variable) to control the loop and determine ticket price based on age
print("\nUsing a flag to control the loop:")
prompt = "\nEnter your age or 'q' to quit: "
prompt += "\nAge: "
active = True
while active:
    age = input(prompt)
    if age == 'q':
        active = False
    else:
        age = int(age)
        if age < 3:
            print("Your ticket is free!")
        elif age < 12:
            print("Your ticket is $10.")
        else:
            print("Your ticket is $15.")

#Method 3: Using a break statement to exit the loop when the user wants to quit and determine ticket price based on age
print("\nUsing a break statement to exit the loop:")
prompt = "\nEnter your age or 'q' to quit: "
prompt += "\nAge: "
while True:
    age = input(prompt)
    if age == 'q':
        break
    else:
        age = int(age)
        if age < 3:
            print("Your ticket is free!")
        elif age < 12:
            print("Your ticket is $10.")
        else:
            print("Your ticket is $15.")