#String function

s="hello world"

print(s)
print("change uppercase")
print(s.upper())
print("change lowercase")
print(s.lower())
print("capitalize")
print(s.capitalize())
print("Title")
print(s.title())
print("count")
print(s.count("l"))
print("endswith")
print(s.endswith("d"))
print("find")
print(s.find("l"))
print("find using index value")
print(s.find("l",2))
print("replace")
print(s.replace("o","0"))
print("")

a="joes"

print("Checking as True / False")

print("")
print("")
print("isupper or not")
print(a.isupper())
print("")
print("islower or not")
print(a.islower())
print("")
print("isalnum or not")
print(a.isalnum())
print("")
print("isalpha or not")
print(a.isalpha())
print("line by line")
print("he\nis\ngood\nboy")

s = "he\nis\ngood\nboy"

print(s)
print(s.splitlines())

print(s.splitlines(True))
print("")
b="he is good"

print(b.split(" "))

b="he,is,good"
print(b.split(","))

a="   hello   "
print("")
print(len(a))
print(len(a.split()))
print(len(a.lstrip()))
print(len(a.rstrip()))

