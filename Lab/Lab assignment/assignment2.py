#write a program to perform Mathematical Operation like(+,-,*,/)


val1 = int(input("Enter value 1"))
val2 = int(input("Enter value 2"))

operator = input("Enter operation")

if operator == "+":
    print(val1+val2)
if operator == "-":
    print(val1-val2)
if operator == "*":
    print(val1*val2)        
if operator == "/":
    print('Division',val1//val2)
