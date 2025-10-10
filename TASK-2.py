#Calculator
num1=float(input("Enter the first number: "))
op=input("Enter the operator (+,-,*,/): ")
num2=float(input("Enter the second number: "))
if op =='+':
    print("result: ",num1+num2)
elif op == '-':
    print("result: ",num1-num2)
elif op == '*':
    print("result: ",num1*num2)
elif op == '/':
    if num2!=0:
        print("result: ",num1/num2)
    else:
        print("number cannot divide by zero")
else:
    print("Invalid operator")