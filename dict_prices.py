prices = {
    "apple" : 125,
    "banana" : 75,
    "orange" : 35,
    "grapefruit" : 90,
    "kiwi" : 85
}

for product, price in prices.items():
    print(f"{product}: {price} грн")

prices["coconut"] = 180
prices["apple"] = 100
del prices["kiwi"]
fruit = input("Enter name of fruit->")
if fruit in prices: #in перевіряє чи є ключ в словнику
    print(f" searching {fruit} = {prices[fruit]} grn")
else:
    print(f"{fruit} is not in prices ")



most_expensive = ""
max_price = 0

for product, price in prices.items():
    if price > max_price:
        max_price = price
        most_expensive = product
print(f"most expensive {most_expensive} = {max_price}grn")
    


