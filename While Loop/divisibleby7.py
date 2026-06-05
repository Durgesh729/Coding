#Print all numbers between a and b that are divisible by 7. 
a=int(input("Enter first number which should be smaller than second: "))
b=int(input("Enter second number: "))
while a<=b:
    if a%7==0:
        print(a)
    a+=1
