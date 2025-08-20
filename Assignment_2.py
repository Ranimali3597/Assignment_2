# Task 1: Check if a Number is Even or Odd

# Take input from user
num = int(input("Enter an integer: "))

# Check even or odd
if num % 2 == 0:
    print(f"{num} is Even.")
else:
    print(f"{num} is Odd.")



# Task 2: Sum of Integers from 1 to 50 Using a Loop

total = 0

# Loop from 1 to 50
for i in range(1, 51):
    total += i

print("The sum of integers from 1 to 50 is:", total)
