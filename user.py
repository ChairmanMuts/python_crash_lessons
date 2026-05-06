"""A class that can be used to represent a user."""
class User:
    """A simple attempt to model a user."""
    def __init__(self, first_name, last_name, email):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.number_of_logins = 0

    def describe_user(self):
        """Print a summary of the user's information."""
        print(f"\nUser: {self.first_name} {self.last_name}")
        print(f"Email: {self.email}")
        print(f"Number of logins: {self.number_of_logins}")

    def greet_user(self):
        """Print a greeting to the user."""
        print(f"Hello, {self.first_name} {self.last_name}! Welcome back!")

    def increment_logins(self):
        self.number_of_logins += 1

    def set_number_of_logins(self, logins):
        if logins >= self.number_of_logins:
            self.number_of_logins = logins
        else:
            print("You can't decrease the number of logins!")

    def reset_logins(self):
        self.number_of_logins = 0
    
