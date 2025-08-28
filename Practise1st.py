# str_input = str(input("Enter any word ill check its palindrome or not\n"))
# length = len(str_input)
# length = length * -1
# i = -1
# rev_str = None
# while i >= length:
#     rev_str = "ert"
#     i = i - 1
# if rev_str == str_input:
#     print(f"Your input is palindrome")
# else:
#     print("not palindrome")
# print(rev_str)
# print(str_input[-1:length])


str_input = str(input("Enter any word ill check its palindrome or not\n"))
length = len(str_input)
rev = ""
while length - 1 >= 0:
    rev = rev + str_input[length-1]
    length = length - 1
if rev == str_input:
    print(f"Your input is palindrome")
else:
    print("not palindrome")

