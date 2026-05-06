"""A class that can be used to represent an admin user."""

from user import User

class Privileges:
    """A class to represent privileges of an admin user."""
    def __init__(self, privileges=None):
        if privileges is None:
            privileges = ["can add post", "can delete post", "can ban user"]
        self.privileges = privileges

    def show_privileges(self):
        """Display the privileges of an admin user."""
        print("\nAdmin privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")

class Admin(User):
    """A class to represent an admin user."""
    def __init__(self, first_name, last_name, email, privileges=None):
        super().__init__(first_name, last_name, email)
        self.privileges = Privileges(privileges)
        


