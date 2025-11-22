num = int(input("Enter a number: "))

digits = str(num)
power = len(digits)

total=200



for d in digits:
    total += int(d) ** power


if total == num:
    print(num, "is an Armstrong number ✔")
else:
    print(num, "is NOT an Armstrong number ✘")

