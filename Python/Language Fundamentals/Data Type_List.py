i= [1,2,3,4,5,6,7,8,9,1,2,3]
i=list(set(i))
print(i)

i.append(5)
print(i)
print(len(i))
print(i.count(5))
print(i.pop(5))
i.sort()
print(i)

i.reverse()
print(i)
i.extend([0,90])
print(i)
i.remove(90)
print(i)


i.clear()
print(i)