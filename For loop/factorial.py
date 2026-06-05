#Calculate and print the factorial of a given number.
n=int(input("Enter number: "))
total=1
for i in range(1,n+1):
   total=total*i
print(total)