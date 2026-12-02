"""
thisset = {"apple", "banana", "cherry", "apple"}

print(thisset)

# True and 1 is considered the same value: its igonred
thisset = {"apple", "banana", "cherry", True, 1, 2}

print(thisset)

# False and 0 is considered the same value:
thisset = {"apple", "banana", "cherry", False, True, 0}

print(thisset)

# length of set
thisset = {"apple", "banana", "cherry"}
print(len(thisset))

# data types
set1 = {"abc", 34, True, 40, "male"}
print(set1)


# type

myset = {"apple", "banana", "cherry"}
print(type(myset))

# whenever we are creating the empty sets --> we get the dict
s={}
print(type(s))
"""

# functions (methods)
a= {"apple", "banana", "cherry"}
a.add("orange")
print(a)
a.remove("orange")
print(a)
b={"brinjal", "tomato", "potato"}
a.update(b)
print(a)
a.clear()
print(a)

