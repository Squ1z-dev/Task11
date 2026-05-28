
phone_book = {
    "Яна": "097-778-45-67",
    "Максим": "067-987-65-43",
    "Василь": "063-555-12-34"
}

name = input("Введіть ім'я: ")

if name in phone_book:
    print(phone_book[name])
else:
    print("Контакт не знайдено")
