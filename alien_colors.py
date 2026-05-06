#Alien color 1
print('Exercise 1:')
alien_colors = ['green', 'yellow', 'red']
if 'green' in alien_colors:
    print('You have earned 5 points.\n')
else:
    print('\n')

#Alien color 2
print('Exercise 2:')
if 'green' in alien_colors:
    print('You have earned 5 points again.\n')
else:
    print('You have earned 10 points.\n')

#Alien color 3
print('Exercise 3:')
if 'green' in alien_colors:
    print('You have earned 5 points hatrick.\n')
if 'yellow' in alien_colors:
    print('You have earned 10 points.\n')
if 'red' in alien_colors:
    print('You have earned 15 points.\n')

#Exercise 4 and 5
print('Excercise 4:')
age = 4
if age < 2:
    print('You are a baby.\n')
elif age < 4:
    print('You are a toddler.\n')
elif age < 13:
    print('You are a kid.\n')
elif age < 20:
    print('You are a teenager.\n')
elif age < 65:
    print('You are an adult.\n')
elif age > 65:
    print('You are an elder.')


