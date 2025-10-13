
even_numbers = []
odd_numbers = []

n = int(input("How many numbers do you want to enter? "))


for i in range(n):
    num = int(input(f"Enter number {i+1}: "))
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)
print("\nEven numbers:", even_numbers)
print("Count of even numbers:", len(even_numbers))

print("Odd numbers:", odd_numbers)
print("Count of odd numbers:", len(odd_numbers))
