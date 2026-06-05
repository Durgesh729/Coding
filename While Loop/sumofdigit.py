#Find and print the sum of digits of the given number.
n=input("Enter number : ")
total=0
i=0
while i<len(n):
    total+=int(n[i])
    i+=1
print(total)