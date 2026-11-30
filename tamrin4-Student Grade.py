
students = []

while True:
    print("\n1. Sabte daneshjo")
    print("2. Namayeshe moadel daneshjoha")
    print("3. Moratab sazi bar asas moadel")
    print("4. Bishtarin moadel")
    print("5. Kamtarin moadel")
    print("6. Daneshjoha mosharat")
    print("7. Khoroj")

    choice = input("Entekhab konid: ")

    if choice == "1":
        name = input("Name: ")
        family = input("Family: ")

        grades = []
        units = []

        count = int(input("Tedad dars ha: "))

        for i in range(count):
            grade = float(input("Nomre: "))
            unit = int(input("Vahed: "))

            grades.append(grade)
            units.append(unit)

        total_grade = 0
        total_units = 0

        for i in range(count):
            total_grade += grades[i] * units[i]
            total_units += units[i]

        average = total_grade / total_units

        student = {
            "name": name,
            "family": family,
            "average": average
        }

        students.append(student)

        print("Daneshjo sabt shod.")

    elif choice == "2":
        for s in students:
            print(s["name"], s["family"], round(s["average"], 2))

    elif choice == "3":
        sorted_students = sorted(
            students,
            key=lambda x: x["average"],
            reverse=True
        )

        for s in sorted_students:
            print(s["name"], s["family"], round(s["average"], 2))

    elif choice == "4":
        if len(students) > 0:
            best = max(students, key=lambda x: x["average"])
            print(best["name"], best["family"], round(best["average"], 2))
        else:
            print("Daneshjoi sabt nashode ast.")

    elif choice == "5":
        if len(students) > 0:
            worst = min(students, key=lambda x: x["average"])
            print(worst["name"], worst["family"], round(worst["average"], 2))
        else:
            print("Daneshjoi sabt nashode ast.")

    elif choice == "6":
        found = False

        for s in students:
            if s["average"] < 12:
                print(s["name"], s["family"], round(s["average"], 2))
                found = True

        if found == False:
            print("Daneshjoi mosharati vojod nadarad.")

    elif choice == "7":
        break

    else:
        print("Entekhab eshtebah ast.")