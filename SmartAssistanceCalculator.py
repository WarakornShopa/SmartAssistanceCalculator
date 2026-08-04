first_number = int(input("Please put your first number : "))
operator = input("Please choose your opperation (+,-,*,/,**) : ")
second_number = int(input("please put your second number : "))
result = 0

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/":
    result = first_number / second_number
elif operator == "**":
    result = first_number ** second_number

print("result :",result)