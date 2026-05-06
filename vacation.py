vacation_places = {}

 #prompt user for their name and response
name = input("What is your name? ")
response = input("If you could visit one place in the world, where would you go? ")
another = input("When do you want to go? ")
food = input("What food do you want to eat there? ")

#store the response in the dictionary
#vacation_places["name"] = name
#vacation_places["place"] = response
#vacation_places["when"] = another
#vacation_places["food"] = food

#find out if anyone else is going to take the poll
repeat = input("Would you like to let another person respond? (yes/no) ")
while repeat.lower() == 'yes':
    name = input("\nWhat is your name? ")
    response = input("If you could visit one place in the world, where would you go? ")
    another = input("When do you want to go? ")
    food = input("What food do you want to eat there? ")

    #store the response in the dictionary
    vacation_places["name"] = name
    vacation_places["place"] = response
    vacation_places["when"] = another
    vacation_places["food"] = food

    repeat = input("Would you like to let another person respond? (yes/no) ")

# Polling is complete. Show the results.
print("\n--- Vacation Places ---")
for i, value in vacation_places.items():
    print("- " + i.title() + ": " + value.title())


