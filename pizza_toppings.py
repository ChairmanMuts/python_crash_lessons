prompt = "\nPlease enter a pizza topping (or 'quit' to finish): "
prompt += "\n- Pepperoni\n- Mushrooms\n- Onions\n- Sausage\n- Bacon\n- Extra cheese\n- Black olives\n- Green peppers\n- Pineapple\n- Spinach\n"
pizza_topping = input(prompt)
while pizza_topping.lower() != 'quit':
    print(f"Adding {pizza_topping} to your pizza.\n")
    pizza_topping = input(prompt)
print("Finished making your pizza!")
