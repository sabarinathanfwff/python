#if

"""
Write a program to check whether a person is eligible to vote.

"""
age=int(input("Enter your age"))

if age >=18 and age <150 :
    print(age," your age is eligible for voting")
elif age > 120:
    print("you  need upload your DOB cert....")
else:
    print("your age not eligible for voting....!!!")