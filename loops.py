# 18. Print numbers from 1 to 100 using for loop

for i in range(1, 101):
    print(i)


# 19. Print numbers from 100 to 1 using while loop

i = 100
while i >= 1:
    print(i)
    i -= 1


# 20. Print all even numbers between 1 and 50

for i in range(1, 51):
    if i % 2 == 0:
        print(i)


# 21. Multiplication table of a user-entered number

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# 22. Sum of first N natural numbers

n = int(input("Enter N: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


# 23. Skip multiples of 3 using continue and stop at 15 using break

for i in range(1, 21):
    if i == 15:
        break
    if i % 3 == 0:
        continue
    print(i)


# 24. Search for an employee ID using loop, break and else

employees = [101, 102, 103, 104, 105]

emp_id = int(input("Enter employee ID to search: "))

for emp in employees:
    if emp == emp_id:
        print("Employee ID found")
        break
else:
    print("Employee ID not found")