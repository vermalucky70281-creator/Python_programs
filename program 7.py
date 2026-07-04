# to check leap year.
year = int(input("Enter the year : "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
	print(" Leap year found.")
else :
	print("Leap year not found.")