#Calculate and print the factorial of a given number. 
n=int(input("Enter number for factorial : "))
total=1
i=1
while i<=n:
    total=total*i
    i+=1
print(total)