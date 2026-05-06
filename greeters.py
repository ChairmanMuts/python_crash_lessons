def greet_user(username):
    """Display a simple greeting."""
    print(f"Hello, {username.title()}!")

greet_user("Alice")
greet_user("Bob")
greet_user("Charlie")

def display_message(username="everyone"):
    """Display a simple message."""
    print(f"Welcome to the Python programming world, {username.title()}!")

display_message("Adyeeri")

def favorite_book(title):
    """Display a message about someone's favorite book."""
    print(f"One of my favorite books is '{title.title()}'.")

favorite_book("To Kill a Mockingbird")
favorite_book("1984")
favorite_book("The Great Gatsby")