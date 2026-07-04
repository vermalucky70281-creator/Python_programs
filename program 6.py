# palindrome check.
list1 = ["joy","boy","boy","joy",]
copy_list1 = list1.copy()
copy_list1.reverse()
if (copy_list1 == list1):
	print("It is palindrome.")
else :
	print("It's not palindrome.")