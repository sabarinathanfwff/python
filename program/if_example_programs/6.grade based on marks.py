#if

"""
Write a program to display the grade based on marks:
"""
a=int(input("Enter a mark :"))

if a >= 90 and a <= 100:
    print(a,"Your grade is A")
    
elif a>75 and a < 90:
    print(a,"Your grade is B")
    
elif a>60 and a < 75:
    print(a,"Your grade is C")

elif a>35 and a < 60:
    print(a,"Your grade is D")
else:
    print(a," your grade is Fail...")


    