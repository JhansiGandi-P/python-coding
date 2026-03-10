
numbers = [12,45,34,23,45,22,34,45,67,7,7,8,2,34,90]
largest = numbers[0]

for n in numbers:
    if n > largest:
        largest = n 

print(largest)