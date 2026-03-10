
number = int(input("enter the value : "))

a, b = 0, 1

for i in range(2, number):
    print(a, end=" ")
    a, b = b, a+b