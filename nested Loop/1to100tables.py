# Print the multiplication tables for all numbers from 1 to 10.
a=int(input("Enter number: "))
b=int(input("Enter number: "))
for n in range(a,b+1):
    print(f"\ntable of {n} \n")
    for m in range(1,11):
        print(f"{n}X{m}={n*m}")
