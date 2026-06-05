# Find the LCM (Least Common Multiple) of two given numbers. 
a = 12
b = 18

i = 1

while True:
    multiple = a * i

    if multiple % b == 0:
        print(multiple)
        break

    i += 1
