pet_0 = {
    'name': 'buddy',
    'species': 'dog',
    'breed': 'golden retriever',
    'owner': 'john'
}
pet_1 = {
    'name': 'whiskers',
    'species': 'cat',
    'breed': 'siamese',
    'owner': 'sarah'
}
pet_2 = {
    'name': 'tweety',
    'species': 'bird',
    'breed': 'canary',
    'owner': 'michael'
}
pets = [pet_0, pet_1, pet_2]

pet_3 = {
    'name': 'max',
    'species': 'dog',
    'breed': 'labrador',
    'owner': 'emily'
}
pets.append(pet_3) 
for pet in pets:
    for key, value in pet.items():
        print(f"{key.title()}: {str(value).title()}")
    print("\n")