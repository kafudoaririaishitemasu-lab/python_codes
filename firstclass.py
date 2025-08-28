# a = 5
# b = 2
# c = 7
# print(a > b)
# print(a > b and b > c)
# print(a > b or b > c)

# print(a & b)
# print(a | b)

# a = int(input ("Enter a number\n"))
# b = (input(""))
# print(a+b)
#print(f"sum of {a} and {b} is {a+b}")
# a = 1
# for i in range(1 , 50, 3):
#     print(i)
#     a = a+1

class Demo:
    name = "a"
    def __init__(self, args):
        self.name = args
obj = Demo("kio")
obj.name = "ayush"
print(obj.name)
onj = Demo("maria")
print(__name__)

class Child(Demo):
    pass
ch