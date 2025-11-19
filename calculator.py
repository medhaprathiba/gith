num1=float(input("Enter the number1:"))
num2=float(input("Enter the number2:"))
print("Select operation:+ - * /")
choice=input("Enter the operation:")
if choice=='+':
    print("Result:",num1+num2)
elif choice=='-':
    print("Result:",num1-num2)
elif choice=='*':
    print("Result:",num1*num2)
elif choice=='/':
    if num2!=0:
        print("Result:",num1/num2)
    else:
        print("Error! Division by zero.")
else:
    print("Invalid operators.")