#calculator
# first=30
# second=10

first = int(input("Enter first number:"))
second = int(input("Enter second number:"))

# defined function
def add(x,y):
    return x+y

def subtract(x, y):
     return x-y

def multiply(x, y):
    return x*y

def divide(x, y):
    if y==0:
        return "division by zero is not possible"
    else:
        return x/y

# define gareko function lai operator ma call gareko

operator=input("Enter operator:")
if operator=="":
    print("enter operator")

if operator=="+":
    result=add(first,second)
    print(result)

if operator=="-":
    result=subtract(first,second)
    print(result)

if operator=="*":
    result=multiply(first,second)
    print(result)

if operator=="/":
    result=divide(first,second)
    print(result)


