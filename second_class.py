class Shivam:
    name = ""
    a = 0

    def __init__(self,name=None):
        print("constructor called")
        self.name = name

    def sum(self, a, b):
        return a+b

    def __str__(self):
        return f"{self.name} is object"

    def reverse(self):
        return self.name [::-1]




obj_of_shivam = Shivam("shivam")
obj_of_ayush = Shivam()

print(obj_of_shivam.name)

print(obj_of_ayush)
print(obj_of_shivam)