prompt = "\nPlease enter the name of a city (or 'quit' to exit): "
prompt += "\nCity: "
while True:
    city = input(prompt)
    if city.lower() == 'quit':
        break
    else:
        print(f"I'd love to visit {city.title()}!")
        