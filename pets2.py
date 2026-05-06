def describe_pet(animal_type, pet_name="unknown"):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet(animal_type='hamster', pet_name='harry')
describe_pet(animal_type='dog', pet_name='willie')

# Positional arguments must be in the same order as the parameters in the function definition.
describe_pet('hamster', 'harry')
describe_pet('dog', 'willie')

# Keyword arguments can be in any order.
describe_pet(pet_name='harry', animal_type='hamster')
describe_pet(pet_name='willie', animal_type='dog')
describe_pet("harry")

#8.3. T-shirt
def make_shirt(size="large", message="I love Python"):
    """Display information about a shirt."""
    print(f"\nThe shirt size is {size}.")
    print(f"The message on the shirt is '{message}'.")

make_shirt(size="large", message="I love Python")
make_shirt(size="medium", message="Edin Hazzard is the best football player in the world")

#8.5. Cities
def describe_city(city_name, country_name="unknown"):
    """Display information about a city."""
    print(f"\n{city_name.title()} is in {country_name.title()}.")

describe_city("Karachi", "Pakistan")
describe_city("Lahore", "Pakistan")
describe_city("New York", "USA")
describe_city("reykjavik", "Iceland")
