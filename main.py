# This program counts the number of digits in a positive integer entered by the user.
num = int(input("Enter a positive number: "))
count = 0
# If the number is 0, it has 1 digit
if num == 0:
    count = 1
else:
    while num > 0:
        num = num // 10
        count += 1
print("Number of digits:", count)