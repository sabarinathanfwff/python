user = str(input("Enter your name: "))
age = int(input("Enter your age: "))

if age < 18:
    print("Sorry!", user, "you are not eligible for voting ~~")

elif age <= 30:
    print("Hello!", user, "you are eligible for voting!!!")
    print("You are a young adult. Congratulations!")

elif age <= 40:
    print("Hello!", user, "you are eligible for voting!!!")
    print("You are an adult. Congratulations!")

elif age <= 60:
    print("Hello!", user, "you are eligible for voting!!!")
    print("You are a senior adult. Congratulations!")

else:
    print("Hello!", user, "you are eligible for voting!!!")
    print("You are a senior citizen. Congratulations!")
