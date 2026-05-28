person = {
    "name" : "Maksym",
    "age" : 17,
    "city" : "Ivano-Frankivsk",
    "hobby" : "swimming"
    
}
print(person)
person["email"] = "maxshevthuk1604@gmail.com"
person["age"] = 16
del person["hobby"]
print(person.keys())#ключ це ім'я елементу
print(person.values())#значення це його значення 
