
x=range(10,20)
print(x)


for i in x:
    print(i)

for i in range(1,11):
    print(i,end=" ")

# 0===>index, 100==>range, 2===>step
r=range(0,100,2)
for i in r:
    print(i, end=" ")



l=list(range(100))
print(l)
print(l[2])


t=tuple(range(10))
print(t)

i=list(range(0,20,2))
print(i)
# calling the index
print(i[-1])

# slice upto 1
print(i[:1])

# wrap the single item in a list
print([i[5]])


l=list(range(100,2,-1))
print(l)