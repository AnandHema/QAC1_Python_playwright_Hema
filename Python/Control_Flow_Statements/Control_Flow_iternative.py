# Determine if a day number corresponds to a weekday or weekend.
days_to_check =[2]
results=[]
for day in days_to_check:
    if 1<= day <= 5:
        results.append((day,"Weekday"))
    elif day in (6,7):
        results.append((day,"Weekend"))
    else:
        results.append((day,"Invalid"))
print(results)


num=19
if num >1:
   for i in range(2,num):
       if num%i==0:
           print(num," is Not a Prime Number")
           break
   else:
       print(num," Is a Prime number")
else:
   print(num, " Is not a Prime number")
