# Check whether the given number is an Armstrong number.
n=input("Enter number for armstrong :")
total=0
i=0
while i<len(n):
    total=total+int(n[i])**len(n)
    i+=1
    
if total==int(n):
    print("it armstrong number")
else:
    print("its not armstorng numner")