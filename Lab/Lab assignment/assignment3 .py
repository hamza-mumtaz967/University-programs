
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /, %): ")
if operation == '+':
    result = num1 + num2
    op_name = "Addition"
elif operation == '-':
    result = num1 - num2
    op_name = "Subtraction"
elif operation == '*':
    result = num1 * num2
    op_name = "Multiplication"
elif operation == '/':
    result = num1 / num2
    op_name = "Division"
elif operation == '%':
    result = num1 % num2
    op_name = "Modulus"
else:
    print("Invalid operation")
    exit()
print(f"First Number: {num1}")
print(f"Second Number: {num2}")
print(f"Operation: {op_name}")
print(f"Result: {result}")
# End 