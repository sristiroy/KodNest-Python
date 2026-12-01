products = [
    ["P101", "Keybord", 1200],
    ["P102", "Mouse", 600],
    ["P103", "Monitor", 8500],

    ]
required_code = "P103"
for product in products:
    if product[0] == required_code:
        print(product)
        break


    products = {
    "P101": ["Keybord", 1200],
    "P102": ["Mouse", 600],
    "P103": ["Monitor", 8500],
    }
print(products["P103"])

#Check if key exist
products={
    "P101":["Keyboard",1200],
    "P102":["Mouse",600],
}
required_code = "P103"
if required_code in products:
    print(products[required_code])
else:
    print("Product not found")

#Using get() for safe lookup

product=products.get("P102")

if product is None:
    print("Product not found")
else:
    print("product")

#updating product trhough the key
products={
    "P101":["Keyboard", 1200],
    "P102":["Mouse",600]
}
products["P102"][1] = 650

print(products["P102"])