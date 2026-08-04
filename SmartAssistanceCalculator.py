con = 1
subjects = []
credits = []
scores = []

print("=================================")
print("    SMART STUDENT CALCULATOR")
print("=================================\n")

while(con == 1):

    print("=================================")
    print("    SMART STUDENT CALCULATOR")
    print("=================================\n")
    print("1. Basic Calculator")
    print("2. GPA Calculator")
    print("3. Final Score Calculator")
    print("4. BMI Calculator")
    print("5. Compound Interest")
    print("6. Unit Converter")
    print("7. Exit")

    choice = int(input("\nPlease input your choice : "))

    if choice == 1:
        print("\n--------------------------------------------------------------------")
        print("info : This is for narmal calculation using + - * / **")
        print("--------------------------------------------------------------------")
        first_number = int(input("\nPlease put your first number : "))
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

        print("\nresult :",result)
        print("\n--------------------------------------------------------------------\n")

    if (choice == 2):
        subcon = 1
        while subcon == 1:
            tempsub = input("subject : ")
            subjects.append(tempsub)
            tempcredit = int(input("credit : "))
            credits.append(tempcredit)
            tempgrade = int(input("score : "))
            scores.append(tempgrade)
            exitgpa = input("want to continue? (yes/no) : ")
            if exitgpa == "no":
                subcon = 0
        print("\n-----------------------------------------")
        print("Subject      Credit   Grade   score")
        print("-----------------------------------------")
        for i in range(len(subjects)):
            tempgrade = "F"
            if scores[i] >= 80:
                tempgrade = "A"
            elif scores[i] >= 75:
                tempgrade = "B+"
            elif scores[i] >= 70:
                tempgrade = "B"
            elif scores[i] >= 65:
                tempgrade = "C+"
            elif scores[i] >= 60:
                tempgrade = "C"
            elif scores[i] >= 55:
                tempgrade = "D+"
            elif scores[i] >= 50:
                tempgrade = "D"
            else:
                tempgrade = "F"
            print(f"{subjects[i]:<15}{credits[i]:<8}{tempgrade:<8}{scores[i]:<8}")
        print("\n")