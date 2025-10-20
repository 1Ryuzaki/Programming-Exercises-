names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"]
search = input ("Enter the name to search: ")

if search in names:
    print(search, "is found in the list!")
else:
    print(search, "is not in the list!")