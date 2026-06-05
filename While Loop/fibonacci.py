#Print the Fibonacci series up to n terms.
first=0
second=1
i=0
n=int(input("Enter number: "))
while i<=n:
    print(first)
    next=first+second
    first=second
    second=next
    i+=1
    if n<=first:
        break
