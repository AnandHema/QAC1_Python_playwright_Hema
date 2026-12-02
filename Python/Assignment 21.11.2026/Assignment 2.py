""""
# Pattern 1
for i in range(1,11):
    for j in range(1,11):
        print(j,end=" ")
    print()

# Pattern
for i in range(1,11):
    for j in range(1,11):
        print(i,end=" ")
    print()


# Pattern
for i in range(10,0,-1):
    for j in range(10,0,-1):
        print(i,end=" ")
    print()

# Pattern
for i in range(10,0,-1):
    for j in range(10,0,-1):
        print(j,end=" ")
    print()


# pattern
a=65
for i in range (1,27):
    for j in range (1,27):
        print(chr(a),end=" ")
    print()
    a=a+1

# pattern
a=90
for i in range (26,0,-1):
    for j in range (27,0,-1):
        print(chr(a),end=" ")
    print()
    a=a-1

for i in range (90,64,-1):
    for j in range (1,11):
        print(chr(i),end=" ")
    print()


for i in range (1,11):
    for j in range (78,64,-1):
        print(chr(j),end=" ")
    print()


# WAP to get * in 10 rows
n=int(input("Enter a number of rows:"))
for i in range(n):
        print("*"*n)


# WAP in this 12345678910 in 10 rows and 10 columns
n=int(input("Enter a number of rows:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end=" ")
    print()


# WAP in this way 111111,2222,3333 in 10 rows
n=int(input("Enter a number of rows:"))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,end=" ")
    print()


# wap to print string of AAAA, BBBB, CCCC... in 10 rows
n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(chr(64+i),end=" ")
    print()

# wap to print string of ABCDEF,ABCDEF... in 10 columns
n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(chr(64+j),end=" ")
    print()


#wap to print string of 10987654321,10987654321... in 10 columns
n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(n+1-j,end=" ")
    print()


#wap to print number of 1010101010,9999999... in 10 rows
n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(n+1-i,end=" ")
    print()

#wap to print string of reserve of alphabets in upper case in rows and columns

n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(char(64+1-i),end=" ")
    print()

#wap to print string of reserve of alphabets in upper case in rows and columns(jihfedca)
n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    for j in range(1, n+1):
        print(char(64+1-j),end=" ")
    print()
"""

# WAP Right angle triage
# Approach 1
n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    print("*" * i)


# Approach 2
n=int(input("Enter a number of rows:"))
for i in range(1, n+1):
    for j in range(i):
        print("*" * i)
    print()
