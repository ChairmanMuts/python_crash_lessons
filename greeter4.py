def greet_users(names):
    """Print a simple greeting to each user in the list."""
    for name in names:
        print(f"\n Hello, {name.title()}!")
usernames = []
while True:
    name = input("Please enter your name (or 'q' to quit): ")
    if name == 'q':
        break
    usernames.append(name)  
greet_users(usernames)
