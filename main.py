# Concession stand
foods = []
total = 0

menu = {
    "pizza": 3.00,
    "nachos": 4.50,
    "popcorn": 6.00,
    "fries": 2.50,
    "soda": 3.00
}

print('-------- MENU --------')
for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print('----------------------')

while True:
    food = input("Select an item (press q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        foods.append(food)

print('\n----- YOUR ORDER -----')
for food in foods:
    total += menu.get(food)
    print(f"{food} = ${menu.get(food):.2f}")

print(f'\nYour total is ${total:.2f}')