a = int(input("enter num1: "))
b = int(input("enter num2: "))
op = input("enter operation: ")


def calculator(a, b, op):
    if op == "+":
        return a+b
    elif op == "-":
        return a-b
    elif op == "*":
        return a*b              
    elif op == "/":
        return a/b
    else:
        return "invalid operator"

print(calculator(a, b, op))