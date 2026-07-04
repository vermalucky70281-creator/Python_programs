# to check armstrong number.
a = int(input("Enter a number: "))
a_str = str(a)
a_digits = len(a_str)

sum_of_powers = 0
for digit in a_str:
    sum_of_powers += int(digit) ** a_digits

if sum_of_powers == a:
    print(" Armstrong number.")
else:
    print("Not an Armstrong number. ")