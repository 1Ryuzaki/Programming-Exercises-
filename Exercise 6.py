user = input("Enter your password: ")
password = "123456"

while user != password:
    print("Wrong password")
    user = input("Enter your password: ")
print("Correct!")