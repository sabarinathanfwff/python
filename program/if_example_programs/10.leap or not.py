#if

"""
Write a program to check whether a year is a leap year.
"""

a= int(input("Enter a year for checking leap or not :"))

if a%4==0:
    print(a,"leap year")
else:
    print("not leap year")