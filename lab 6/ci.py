numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Total even numbers:", even_count)
print("Total odd numbers:", odd_count)

numbers = [2, 3, 4, 5, 6, 7, 8, 9, 10]
count = 0

for num in numbers:
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            count += 1

print("Total prime numbers:", count)
