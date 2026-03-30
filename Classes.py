class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def sum(self):
        return self.a + self.b

    def sub(self):
        return self.a - self.b

    def mul(self):
        return self.a * self.b

    def divide(self):
        return self.a / self.b


class Output:
    def display(self, text):
        print(f"********* {text} *********")



obj = Calculator(10, 20)
out = Output()


out.display(obj.sum())
out.display(obj.sub())
out.display(obj.mul())
out.display(obj.divide())

# class Calculator:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#
#     def sum(self):
#         return self.a + self.b
#
#     def subtract(self):
#         return self.a - self.b
#
#     def mul(self):
#         return self.a * self.b
#
#     def divide(self):
#         return self.a / self.b
#
#
#
#
#
#
# obj = Calculator(10, 20)
# result = obj.sum()
# ghatau=obj.subtract()
# gunaa=obj.mul()
# bhaaga=obj.divide()
#
#
# obj.sum()
# print("sum is",result)
# obj.subtract()
# print("sub is",ghatau)
# obj.mul()
# print("mul is",gunaa)
# obj.divide()
# print("divide is",bhaaga)
#