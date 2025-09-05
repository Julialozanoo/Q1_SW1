from pyscript import display

restaurant_name = 'Huntreats'  # String
owner_name = 'Julia Lozano'    # String
year_established = 2025        # Integer

menu_prices = {
    'Ramen': 200,
    'Takoyaki': 150,
    'Tteokboki': 200,
    'California Maki': 250,
    'Chicken Buffalo': 300
}  # Dictionary
product_names = ['Ramen', 'Takoyaki', 'Tteokboki', 'California Maki', 'Chicken Buffalo']
business_hours = '7:00 - 23:00' #string
has_delivery = True #boolean
tax_rate = 0.05
common_allergens = ('egg', '')

display(restaurant_name, target="rest-name")
display(f'Founder: {owner_name}', target="owner-name")
#displaying the menu
display(product_names[0], target="row1col1")
display(f'₱ {menu_prices['Ramen']}', target="row1col2")

display(product_names[1], target="row2col1")
display(f'₱ {menu_prices['Takoyaki']}', target="row2col2")

display(product_names[2], target="row3col1")
display(f'₱ {menu_prices['Tteokboki']}', target="row3col2")

display(product_names[3], target="row4col1")
display(f'₱ {menu_prices['California Maki']}', target="row4col2")

display(product_names[4], target="row5col1")
display(f'₱ {menu_prices['Chicken Buffalo']}', target="row5col2")

