#Problem:1

# Check whether a number is Positive, Negative, or Zero.
"""
x = int(input("Enter a number: "))

if x ==0:
    print("x is ZERO")
elif x<0:
    print("x is Negative")
else:
    print("x is Positive")



# Problem :2
# Check whether a number is Even or Odd.

x = int(input("Enter a number: "))
if  x%2==0:
    print("Even")
else:
    print("Odd")

# approach 2
x=8
if x%2==0:
    print("Even")
else:
    print("Odd")



# Problem:3
# Find the largest of two numbers.
n=int(input("Enter a number: "))
o=int(input("Enter a number: "))
if n>o:
    print("Greater")
else:
    print("Lesser")

# Type 2:
m=int(input("Enter a number: "))
n=int(input("Enter a number: "))
if m>n:
    print("Greater")
elif m<n:
    print("Lesser")
else:
    print("Equal")



# Problem:4
# Find the Smallest of three numbers.
a1=int(input("Enter a number: "))
a2=int(input("Enter a number: "))
a3=int(input("Enter a number: "))
if a1<a2 and a1<a3:
    print("First number is a smaller number")
elif a2<a1 and a2<a3:
    print("Second number is a smaller number")
else:
    print("Third number is a smaller number")



# Problem:5
# Find the largest of three numbers.
a1=int(input("Enter a number: "))
a2=int(input("Enter a number: "))
a3=int(input("Enter a number: "))
if a1>a2 and a1>a3:
    print("First number is a Largest number")
elif a2>a1 and a2>a3:
    print("Second number is a Largest number")
else:
    print("Third number is a Largest number")




# Problem:6
# Check whether a character is a Vowel or Consonant.
v="a,i,e,o,u,s"
b=str(input("Enter a character: "))
if b in v :
    print("This character belong to vowels")
else:
    print("This character belong to Consonants")



# Problem:7
# Check whether a person is eligible to vote.
a=int(input("Enter a person age: "))
if a >=18:
    print("Your eligible to vote")
else:
    print("Your not eligible to vote")



# problem:8
# Check whether a person is eligible to vote.
u=21
if u>=18:
    print("Your eligible to vote")
else:
    print("Your not eligible to vote")



# problem:9
# Check whether a given year is a Leap Year.
y=int(input("Enter a year: "))
if(y % 4 == 0 and y % 100 == 0) or (y % 400 == 0):
    print("Its a leap year")
else:
    print("It's not a leap year")



# problem:10
# Calculate grade based on marks entered by the user.
v=int(input("Enter a marks: "))
if v>=600 and v>=500:
    print("Grade of student is A+")
elif v>=500 and v>=400:
    print("Grade of student is A-")
elif v>=400 and v>=300:
    print("Grade of student is B+")
elif v>=300 and v>=200:
    print("Grade of student is B-")
elif v>=200 and v>=100:
    print("Grade of student is C+")
elif v>=100 and v>=90:
    print("Grade of student is C")
else:
    print("Better luck next time")



# Problem: 11
# Verify a password entered by the user.
i=int(input("Enter a PASSWORD: "))
if i=="Hemaanand@30":
    print("Correct password")
else:
    print("Wrong password")
print("*****************************")

l=u=p=d=0
password="Hemaanand@30"
has_space=False

if len(password) >=8:
    for ch in password:
        if ch.isspace():
            has_space=True
        elif ch.islower():
            l +=1
        elif ch.isupper():
            u +=1
        elif ch.isdigit():
            d +=1
        else:
            p +=1

# Ensure no spaces AND the required counts are met
if not has_space and l >= 1 and u >=1 and d >= 1 and p >= 1:
    print("Valid password")
else:
    print("Invalid password")



# Problem 12:
# Calculate discount based on purchase amount.
# Note: in python if False and True evaluates to False
c= 8000
if c>=2000:
    print("The discount on the prize is 50%")
elif c>=1000:
    print("The discount on the prize is 20%")
else:
    print("The discount on the prize is 10%")

# Problem 13:
# Check whether a number is divisible by 5 and 11.
num=55
if num %5==0 and num %11==0:
    print("The number is divisible by 5 and 11")
else:
    print("The number is not divisible by 5 and 11")

# Program 14:
# Check whether a number is a multiple of 3.
num=15
if num %3==0:
    print("The number is divisible by 3")
else:
    print("The number is not divisible by 3")


# from curses.ascii import isupper, isdigit

Problem 15:
# Check whether a character is an Alphabet, Digit, or Special Character.
g=str(input("Enter a character: "))
if g.isupper():
    print("The character is uppercase")
elif g.islower():
    print("The character is lowercase")
elif g.isdigit():
    print("The character is digits")
else:
    print("The character is special character")


# Program 16:
# Determine whether a number is a two-digit, three-digit, or more.
num=100
if num is [0-9]:
    print("The number single digit")
elif num is [10-99]:
    print("The number double digits")
elif num is [100-999]:
    print("The number is three digits")
else:
    print("This is not a number")


# Problem 17:
# Check whether a person is eligible for a senior citizen discount.
h=int(input("Enter a number: "))
if h>=60:
    print("The person is eligible for a senior citizen discount")
else:
    print("The person is not eligible for senior citizen discount")


# Problem 18:
# Find the absolute value of a number using conditions.
num=float(input("Enter a number: "))

if num<0:
    abs_val=-num
else:
    abs_val=num
print("Absolute value",abs_val)


# Problem 19:
# Check whether a student has passed or failed based on marks.
n=560
if n>=600:
    print("The student is passed")
else:
    print("The student is failed")


# Problem 20
# Determine the type of triangle based on its sides.

Triangle types by side length
Equilateral: All three sides are equal (a == b == c).

Isosceles: Exactly two sides are equal (a == b or b == c or a == c).

Scalene: All three sides have different lengths (a != b and b != c and a != c).



a= float(input("Enter a side a: "))
b= float(input("Enter a side b: "))
c= float(input("Enter a side c: "))

if a <=0 or b<=0 or c<=0 or (a+b<=c) or (a+c<=b) or (b+c<=a):
    print("Not a valid triage.")
elif a==b==c:
    print("Equilateral triangle")
elif a==b or b==c or a==c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")



# Problem 21
# Determine the type of angle (Acute, Right, Obtuse).

# Angle ranges
# Acute angle: Greater than 0° and less than 90° (0 < angle < 90)
#
# Right angle: Exactly 90° (angle == 90)
#
# Obtuse angle: Greater than 90° and less than 180° (90 < angle < 180)

angle = float(input("Enter angle in degrees of triangle: "))
if angle <=0 or angle>=180:
    print("Angle is outside the Acute, Right, or Obtuse range")
elif angle <90:
    print("The angle is acute angle")
elif angle ==90:
    print("The angle is right angle")
else:
    print("The angle is obtuse angle")



Problem 22:
# Check whether a number lies within a given range.

x=[2,4,6,3,6,7,0]
y=list(input("Enter a number: "))
if x in y:
    print("The number is in the range")
else:
    print("The number is not in the range")


# approach 2:
num = float(input("Enter a number: "))
low =10
high = 50

if low >=num and high >=num:
    print(f"{num} is within the range [{low}, {high}]")
else:
    print(f"{num} is not in the range [{low}, {high}]")



# Problem 23:
# Find the maximum among four numbers.
num1=100
num2=200
num3=300
num4=400
if num1>=num2 and num1>=num3 and num1>=num4:
    print("The num1 is maxium numbers")
elif num2>=num3 and num2>=num4 and num2>=num1:
    print("The num2 is maxium numbers")
elif num3>=num4 and num3>=num1 and num3>=num2:
    print("The num3 is maxium numbers")
elif num4>=num1 and num4>=num2 and num4>=num3:
    print("The num4 is maxium numbers")
else:
    print("The given numbers are equal")


# Problem 24
# Check whether a character is uppercase or lowercase.
p=str(input("Enter a character: "))
if p.isupper():
    print("The character is uppercase")
elif p.islower():
    print("The character is lowercase")
else:
    print("The character is neither uppercase nor lowercase")



# Problem 25
# Determine the season based on the month number.
M= int(input("Enter a number to know the season: "))

list1=[[12,1,2],[3,4,5],[6,7,8],[9,10,11]]

if M in list1[0]:
    print("The season is Winter")
elif M in list1[1]:
    print("The season is Spring")
elif M in list1[2]:
    print("The season is Summer")
elif M in list1[3]:
    print("The season is Fall/Autumn")
else:
    print("The enter number is invalid month number")



# Problem 26
# Create a simple calculator using conditional statements.
num1=int(input("Enter a number1: "))
num2=int(input("Enter a number2: "))
op = input("Input an operator (+,-,*,/,%,//):")
if op =="+":
    print(num1+num2)
elif op =="-":
    print(num1-num2)
elif op =="*":
    print(num1*num2)
elif op =="/":
    print(num1/num2)
elif op =="%":
    print(num1%num2)
elif op == "//":
    print(num1//num2)
else:
    print("Invalid operation")




# Program 27:
# Check whether a number is divisible by both 2 and 3.
num=6
if num %2==0 and num %3==0:
    print("The number is divisible by 2 and 3")
else:
    print("The number is not divisible by 2 and 3")


# Problem 28
# Check whether three numbers can form a valid triangle.
# The rule: For side lengths a > 0, b > 0, and c > 0:
# a+b>c and a+c>B and b+c>a

n1=float(input("Enter a number1: "))
n2=float(input("Enter a number2: "))
n3=float(input("Enter a number3: "))

if n1>0 or n2>0 or n3>0:
    sides = sorted([n1,n2,n3])
    if sides[0]+sides[1]>sides[2]:
        print("The three numbers can form a valid triangle")
    else:
        print("The three numbers cannot form a valid triangle")
else:
    print("The three numbers cannot form a valid triangle")


# Program 29:
# Determine if a day number corresponds to a weekday or weekend.
import datetime
weekno = datetime.datetime.today().weekday()

if weekno <1:
    print("Weekday")
else:
    print("Weekend")


# Problem 30:
# Calculate electricity bill based on usage slabs.
units=float(input("Enter a units consumed: "))
bill = units
if units <=100:
    amount = units *1.5
elif units <=200:
    amount = 100 *1.5+(units-100)*2.5
elif units <=300:
    amount = 100 *1.5+100*2.5+(units-200)*4
else:
    amount = 100 *1.5+100*2.5+100*4+(units-300)*5
print(f"Amount consumed is {amount}")
print("Thank you for using smart electricity billing service")

"""

# Problem 31:
# Determine employee bonus based on years of service.
current_year=int(input("Enter current year: "))
join_year=int(input("Enter join year: "))
diff=current_year-join_year
if (diff>3):
    print("Bonus of Rs :25000/-")
else:
    print("No Bonus for this year")





