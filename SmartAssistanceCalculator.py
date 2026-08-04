con = 1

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
        first_number = float(input("\nPlease put your first number : "))
        operator = input("Please choose your opperation (+,-,*,/,**) : ")
        second_number = float(input("please put your second number : "))
        result = 0

        if operator == "+":
            result = first_number + second_number
        elif operator == "-":
            result = first_number - second_number
        elif operator == "*":
            result = first_number * second_number
        elif operator == "/":
            if second_number == 0:
                print("Cannot divide by zero")
            else:
                result = first_number / second_number
        elif operator == "**":
            result = first_number ** second_number

        print("\nresult :",result)
        print("\n--------------------------------------------------------------------\n")

    elif (choice == 2):
        subjects = []
        credits = []
        scores = []
        weight = []
        grade = []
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
                grade.append(4.0)
            elif scores[i] >= 75:
                tempgrade = "B+"
                grade.append(3.5)
            elif scores[i] >= 70:
                tempgrade = "B"
                grade.append(3.0)
            elif scores[i] >= 65:
                tempgrade = "C+"
                grade.append(2.5)
            elif scores[i] >= 60:
                tempgrade = "C"
                grade.append(2.0)
            elif scores[i] >= 55:
                tempgrade = "D+"
                grade.append(1.5)
            elif scores[i] >= 50:
                tempgrade = "D"
                grade.append(1)
            else:
                tempgrade = "F"
                grade.append(0)
            print(f"{subjects[i]:<15}{credits[i]:<8}{tempgrade:<8}{scores[i]:<8}")
        print("-----------------------------------------")
        sumcredit = sum(credits)
        for i in range(len(subjects)):
            weight.append(grade[i] * credits[i])
        sumweight = sum(weight)
        GPA = sumweight/sumcredit
        print("Total Credit : ",sumcredit)
        print(f"GPA : {GPA:.2f}")
        print("\n")
    elif choice == 7:
        con = 0