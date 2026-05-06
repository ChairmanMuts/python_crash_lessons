sandwich_orders = ['pastrami', 'ham', 'turkey', 'pastrami', 'roast beef', 'pastrami', 'veggie', 'chicken', 'pastrami']
print("Here are the sandwich orders:")
for sandwich in set(sandwich_orders):
    count = sandwich_orders.count(sandwich)
    print(f"- {sandwich} (x{count})")
print('\n')

print("Sorry, we are out of pastrami today.")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')
print('\n')

print("Here are the remaining sandwich orders:")
for sandwich in sandwich_orders:
    print(f"- {sandwich}")
print('\n')

finished_sandwiches = []
while sandwich_orders:
    current_sandwich = sandwich_orders.pop()
    print(f"Making your {current_sandwich} sandwich.")
    finished_sandwiches.append(current_sandwich)
print("\nThe following sandwiches have been made:")
for sandwich in finished_sandwiches:
    print(f"- {sandwich}")