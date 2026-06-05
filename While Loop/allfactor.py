# Print all factors of the given number.
i=1
n=int(input("Enter number: "))
while i<=n:
    if n%i==0:
        print(i)
    i+=1
