phonebook = {
    ("Bagesree", "Sumanan"): "9863974589",
    ("Devika", "v"): "9687135986",
    ("Hari", "K"): "8569321478"
}
hari_phn =phonebook[("Hari", "K")]
print("Hari's Phone number -", hari_phn)

phonebook.update({("Archana","R"): "8963214785"})
print("Updated Phone Book -", phonebook)


phonebook.update({("Bagesree","Sumanan"): "6289679536"})
print("Updated Bagesree's Phone number -", phonebook)

for name, number in phonebook.items():
    print(name ,"-", number)

RemovedPhoneBook = phonebook.pop(("Devika","v"))
print("Removed Devika", phonebook)