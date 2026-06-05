#Calculate the sum of all odd numbers from 1 up to n. 
n=int(input("Enter number: "))
count=1
total=0
while count<=n:
    total+=count
    count+=2
print(total)