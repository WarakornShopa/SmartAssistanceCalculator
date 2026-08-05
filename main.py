con = 1
while(con == 1):

    print("\n=================================")
    print("    SMART ASSISTANCE CALCULATOR")
    print("=================================\n")
    print("1. Basic Calculator")
    print("2. GPA Calculator")
    print("3. Final Score Calculator")
    print("4. BMI Calculator")
    print("5. Compound Interest")
    print("6. Exit")

    choice = int(input("\nPlease input your choice : "))

    if choice == 1:
        print("\n--------------------------------------------------------------------")
        print("info : This is for normal calculation using + - * / **")
        print("--------------------------------------------------------------------")
        first_number = float(input("\nPlease put your first number : "))
        operator = input("Please choose your operation (+,-,*,/,**) : ")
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
        else:
            print("Invalid Operator")

        print("\nresult :",result)
        print("\n--------------------------------------------------------------------\n")

    elif (choice == 2):
        print("\n--------------------------------------------------------------------")
        print("info : This is for calculating GPA and see the grade table")
        print("--------------------------------------------------------------------")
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
    
    elif choice == 3:
        print("\n--------------------------------------------------------------------")
        print("info : This is for calculating how much score you want foe the grade you target")
        print("--------------------------------------------------------------------")

        currentscore = float(input("Current Score : "))
        finalfull = float(input("Final Exam Full Score : "))

        print("\nTarget Grade")
        print("A  =  80")
        print("B+ =  75")
        print("B  =  70")
        print("C+ =  65")
        print("C  =  60")
        print("D+ =  55")
        print("D  =  50")

        target = input("\nEnter Target Grade : ").upper()

        if target == "A":
            targetscore = 80
        elif target == "B+":
            targetscore = 75
        elif target == "B":
            targetscore = 70
        elif target == "C+":
            targetscore = 65
        elif target == "C":
            targetscore = 60
        elif target == "D+":
            targetscore = 55
        elif target == "D":
            targetscore = 50
        else:
            targetscore = 0

        need = targetscore - currentscore

        print()

        if need <= 0:
            print("Congratulations!")
            print("You already reached your target grade")
        elif need > finalfull:
            print("Impossible!")
            print(f"You need {need:.2f} points")
            print(f"But Final Exam has only {finalfull:.2f} points")
        else:
            print(f"You need {need:.2f} points")
            print(f"out of {finalfull:.2f} points")

    elif choice == 4:

        print("\n--------------------------------------------------------------------")
        print("info : This is for calculating BMI")
        print("--------------------------------------------------------------------")

        weight = float(input("Weight (kg) : "))
        height = float(input("Height (cm) : "))

        height = height / 100

        bmi = weight / (height ** 2)

        print()

        if bmi < 18.5:
            status = "Underweight"
        elif bmi < 23:
            status = "Normal"
        elif bmi < 25:
            status = "Overweight"
        elif bmi < 30:
            status = "Obesity Level 1"
        else:
            status = "Obesity Level 2"

        print(f"BMI : {bmi:.2f}")
        print("Status :", status)
    
    elif choice == 5:

        print("\n--------------------------------------------------------------------")
        print("info : This is for calculating Compound Interest")
        print("--------------------------------------------------------------------")

        money = float(input("Initial Money : "))
        rate = float(input("Interest Rate (%) : "))
        year = int(input("Years : "))

        result = money * ((1 + rate/100) ** year)

        print()
        print(f"Money after {year} years : {result:.2f} Baht")
        print(f"Profit : {result-money:.2f} Baht")

    elif choice == 6:
        con = 0
        print("Thank you............")

    else:
        print("Invalid Choice")