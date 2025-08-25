# For loops in Python 
 
''' Use of for loop to find sum 
of numbers from 1 to 100'''

total = 0
for i in range(1,101):
    total += i

print("sum",total)



'''Square of number from 1 to 10''' 

for i in range(1,11):
    print("square:",i**2)



'''Sum of first n natural number'''

n = 10
total = 0

for i in range(1,n+1):
    total += i

print("sum:",total)



'''All even numbers from 1 to 100'''

for i in range(0,101,2):
    print("even sum:",i)



'''Factorial of a number
 using for loop'''

n = 5
factorial = 1

for i in range(1,n+1):
    factorial *= i
print("factorial:",factorial)