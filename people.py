person_0 = {
    'first name': 'gerald',
    'last name': 'agaba',
    'age': 30,
    'city': 'hoima',
}
person_1 = {
    'first name': 'dickson',
    'last name': 'katongole',
    'age': 25,
    'city': 'kampala',
}
person_2 = {
    'first name': 'john',
    'last name': 'tumwebaze',
    'age': 28,
    'city': 'gulu',
}
people = [person_0, person_1, person_2]
for person in people:
    for key, value in person.items():
        print(f"{key.title()}: {str(value).title()}")
    print("\n")