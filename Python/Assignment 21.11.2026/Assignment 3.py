# Check whether a number is Prime or Not.
# what is a prime number?
#  A prime number is a number which is greater than 1 and that can we divided by 1 and itself. ex:2,3,4,7,11,13,
# 4 is not prime number because it can be divided by 1,2,4
"""

num = int(input("Enter a number: "))
# Condition is already applied here for not less 1 means 0 we can
if num <= 1:
  print(num, "is not a prime number")
else:
  for i in range(2, int(num**0.5) + 1):
    if num % i == 0:
      print(num, "is not a prime number")
      break
  else:
    # Runs only if the loop finishes without hitting 'break'
    print(num, "is a prime number")

#
# case:2
num=int(input("Enter a number:"))
if num>1:
    for i in range(2,num):
        if num%i==0:
            print(num,"is a not prime number")
        else:
            print(num,"is a prime number")

# case 3:
num=int(input("Enter a number:"))
if num>1:
    for i in range(2,num):
        if num%i==0:
            print(num,"is a not prime number")
            break
    else:
        print(num,"is a prime number")
else:
    print(num,"is not a prime number")


# case 4:
if num<=1:
    print("not a prime number")
else:
    is_prime=True
    for i in range(2,num):
       if num%i==0:
       is_prime=False
           break
    if is_prime:
        print(num,"is a prime number")
    else:
        print("not a prime number")



# Check whether a year is a Leap Year.
#  Normal year==365
# Leap year == 366days especially in feb as 29 days instead of 28days
# ex: 2024, 2028,2032,2000
# non leap year 2026,2027,2029,2030
year=2009
if year%4==0 and year%100==0 or year%400==0:
    print("The given year is a leap year")
else:
    print("The given year is not a leap year")


# case 2:
year=2028
if year%400==0:
    print("The given year is a leap year")
elif year%100==0:
    print("The given year is a not leap year")
elif year%4==0:
    print("The given year is a leap year")
else:
    print("The given year is not a leap year")

year=2000
if (year%400==0) or (year%4==0) and (year%100!=0):
    print("The given year is a leap year")
else:
    print("The given year is not a leap year")



# Find the Factorial of a Number.
# 5!= 5*4*3*2*1
n=5
factorial=1

for i in range(1,n+1):
    factorial=factorial*i
print("Factorial of 5 is",factorial)


# Generate the Fibonacci Series.
# 0,1,2,3,5,8,13,21...
F=int(input("Enter a number:"))
# default
a=0
b=1

# loop
for i in range(n):
    print(a,end=" ")
    a, b =b, a+b



# Reverse a String.
n="Hema"
s=n[::-1]
print(s)

# case 2:
text=int(input("Enter a text:"))
reverse=""

for char in text:
    reverse=char+reverse
print("Reversed string:",reverse)

# Check whether a String is a Palindrome.
m=malayalam
m=str(input("Enter the name:"))
o=m[::-1]
if m==o:
    print("This is the Palindrome")
else:
    print("This is not Palindrome")


# Count the Occurrence of Characters in a String.
text="Kannada"

count={}

for char in text:
    if char in count:
        count[char]+=1
        # count[char]=count[char]+1
    else:
        count[char]=1
print(count)


# Remove Duplicates from a List.
i= [1,2,3,4,5,6,7,8,9,1,2,3]
i=list(set(i))
print(i)

# case 2:
unique=[]
for x in i:
    if x not in unique:
        unique.append(x)
print(unique)


# case3:
unique_1=list(set(i))
print(unique_1)


# Check whether a Number is an Armstrong Number.
# An amrstrong is a number where the sum of each digit raised to the power of the number of digits equal to the original number
# 3 digits ==> 153,370,371,407
# 4 digits ==> 1634,8208
# 5 digits==> 54748, 92727,9474

x=370
temp=x
sum=0

while temp>0:
    digit=temp%10
    sum=sum+digit**3
    temp=temp//10

if x==sum:
    print("The given number is armstrong number")
else:
    print("The given number is not armstrong number")


# case 2:
num=int(input("Enter a number:"))
digits=len(str(num))
total=0
temp=num
while temp>0:
    digit=temp%10
    total=total+digit**digits
    temp=temp//10

if total==num:
    print("The given number is an armstrong number")
else:
    print("The given number is not an armstrong number")


# WAP to find duplicate test cases
tests=[
    "test_login",
    "test_logout",
    "test_login",
    "test_payment"
]
# test login
duplicates=[]

for  test in tests:
    if tests.count(test)>1 and test not in duplicates:
        duplicates.append(test)
for test in duplicates:
    print(test)


# remove the duplicate
tests=list(set(tests))
print(tests)


# list move all 0 to the end
numbers=[0,1,0,3,12]

result=[]

# first add non-zero values
for num in numbers:
    if num!=0:
        result.append(num)
# Then add zero values
for num in numbers:
    if num==0:
        result.append(num)

print(result)

#WAP to count pass/ Fail result
results=["PASS","FAIL","PASS","FAIL","PASS","FAIL","FAIL","PASS"]

pass_count=0
fail_count=0

for result in results:
    if result=="PASS":
        pass_count+=1
    elif result=="FAIL":
        fail_count+=1

# print(pass_count,fail_count)
# print(pass_count+fail_count)
print("Count of pass","PASS",pass_count)
print("Count of fail","FAIL",fail_count)
print("***************************************")
print("Pass=",results.count("PASS"))
print("Fail=",results.count("FAIL"))

# wap to get exactly failed test's
automation_output={
"login":"Pass",
"Payment":"Fail",
"Logout":"Pass",
"Profile":"Fail"
}
for test, status in automation_output.items():
    if status=="Fail":
        print(test)


# Compare API expected VS Acutal output

expected={"name":"Hema","Status":"Active"}

actual={"name":"Hema","Status":"Inactive"}

for key in expected:
    if expected[key]!=actual[key]:
        print("Mismatch")
        print(key)
        print()
        print(expected[key])
        print(actual[key])

if expected["name"]!=actual["name"]:
    if expected["Status"]==actual["Status"]:
        print("pass")
    else:
        print("fail")


# assert expected["name"]==actual["name"]
# assert expected["Status"]==actual["Status"]


# Remove API for removing the duplicates
ids=[101,103,101,103,109,106,105]
unique_ids=[]

for id in ids:
    if id not in unique_ids:
        unique_ids.append(id)
print(unique_ids)

print(list(set(unique_ids)))

print(list(dict.fromkeys(unique_ids)))
"""


# Find Missing values in API DATA
user={"name":"John","email":"","phone_number":None}
# print("Missing")
# print(user["name"])
# print(user["email"])
# print(user["phone_number"])

for key,value in user.items():
    if value=="" or value is None:
        print(key)

