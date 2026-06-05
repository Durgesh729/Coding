# Find and print the sum of all factors of the given number. 
i=1
total=0
n=int(input("Enter number"))
while i<=n:
    if n%i==0:
        total=total+i
    i+=1
print(total)