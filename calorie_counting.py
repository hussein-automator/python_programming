
# Enter number for menu items selected
burger_choices = int(input())
side_choices = int(input())
drink_choices = int(input())
dessert_choices = int(input())

# Burger items calories
cheeseburgers = 461
fish_burger = 431 
veggie_burger = 420
no_burger = 0

# Side choices items calories
fries = 100
baked_potato = 57
chef_salad = 70
no_salad = 0

# Drink choices items calories
soft_drink = 130
orange_juice = 160
milk = 118
no_drink = 0

# Dessert items calories
apple_pie = 167
sundae = 266
fruit_cup = 75
no_dessert = 0

# Select burger from input digit
if burger_choices == 1:
    burger = cheeseburgers
elif burger_choices == 2:
    burger = fish_burger
elif burger_choices == 3:
    burger = veggie_burger
elif burger_choices == 4:
    burger = no_burger
else:
    print('Enter a number between 1 and 4 to select a burger of your choice')

# Select the side order from the input digit
if side_choices == 1:
    side_order = fries
elif side_choices == 2:
    side_order = baked_potato
elif side_choices == 3:
    side_order = chef_salad
elif side_choices == 4:
    side_order = no_salad
else:
    print('Enter a number between 1 and 4 to select a side order of your choice')

# Select the drink from the input digit
if drink_choices == 1:
    drink = soft_drink
elif drink_choices == 2:
    drink = orange_juice
elif drink_choices == 3:
    drink = milk
elif drink_choices == 4:
    drink = no_drink
else:
    print('Enter a number between 1 and 4 to select a drink of your choice')
    
# Select the dessert from the input
if dessert_choices == 1:
    dessert = apple_pie
elif dessert_choices == 2:
    dessert = sundae
elif dessert_choices == 3:
    dessert = fruit_cup
elif dessert_choices == 4:
    dessert = no_dessert
else:
    print('Enter a number between 1 and 4 to select a dessert of your choice')
    
calc_calories = burger + side_order + drink + dessert
total_calories = calc_calories

# Output total calories consumed
print(f'Your total Calorie count is {total_calories}.')