# char_input = input("Enter a single character: ")
# if len(char_input) == 1:
# 	if char_input.isalpha():
# 		print(f"'{char_input}' is an alphabet.")
# 	elif char_input.isdigit():
# 		print(f"'{char_input}' is a digit.")
# 	else:
# 		print(f"'{char_input}' is a special number.")
# else:
#     print("Please enter only a single character.")

# units = int(input("Enter the units consumed: "))


# if units <= 100:
#    bill = units * 5
# elif units <= 200:
#    bill = (100 * 5) + (units - 100) * 7
# ts  int(input=uni("Enter the units consumed: "))
# # if units <= 100:
# # 	bill = units * 5
# elif units <= 200:
# 	bill = (100 * 5) + (units - 100) * 7
# else:
# 	bill = (100 * 5) + (100 * 7) + (units - 200) * 26

# print("Total bill = ₹", bill)


n = int(input("Enter the number: "))
fact = 1

for i in range (1, n + 1):
	fact *= i
print(f"the factorial of {n} is {fact}")
	

