
try:
    file = open("data.log", "r", encoding="utf-8")
    lines = file.readlines()
    file.close()

except FileNotFoundError:
    print("File data.log peyda nashod!")
    exit()

except Exception as e:
    print("Moshkel dar khondane file:", e)
    exit()


errors = []
error_days = {}

for i, line in enumerate(lines, start=1):

    line = line.strip()

    if line == "":
        continue

    try:
        parts = line.split("/", 3)

        if len(parts) != 4:
            raise ValueError("Format khat eshtebah ast")

        date = parts[0]
        time = parts[1]
        log_type = parts[2]
        message = parts[3]

        if log_type not in ["ERROR", "INFO", "WARNING"]:
            raise ValueError("Noe log namotabar ast: " + log_type)

        if log_type == "ERROR":

            errors.append(line)

            if date not in error_days:
                error_days[date] = 0

            error_days[date] += 1

    except ValueError as e:
        print("Warning! Khata dar khate", i, ":", e)


try:
    file = open("Error.log", "w", encoding="utf-8")

    for error in errors:
        file.write(error + "\n")

    file.close()

except Exception as e:
    print("Moshkel dar zakhire file:", e)


while True:

    print("\n------ Log Management ------")
    print("1- Namayeshe tedade kol error ha")
    print("2- Namayeshe log haye yek tarikh khas")
    print("3- Namayeshe rozi ke bishtarin error ra dashte")
    print("4- Khoroj")

    choice = input("Yek gozine ra entekhab konid: ")

    if choice == "1":

        print("Tedade kole Error ha:", len(errors))
        print("Tamame error ha dar Error.log zakhire shode and.")

    elif choice == "2":

        date_input = input("Tarikh ra vared konid (Mesal: 2026-11-9): ")

        found = False

        error_count = 0
        info_count = 0
        warning_count = 0

        total_count = 0

        print("\nLog haye tarikh", date_input, ":")

        for line in lines:

            parts = line.strip().split("/", 3)

            if len(parts) == 4 and parts[0] == date_input:

                log_type = parts[2]

                if log_type in ["ERROR", "INFO", "WARNING"]:

                    print(line.strip())
                    found = True
                    total_count += 1

                    if log_type == "ERROR":
                        error_count += 1

                    elif log_type == "INFO":
                        info_count += 1

                    elif log_type == "WARNING":
                        warning_count += 1

        if found:
            print("\nTedade kole log ha:", total_count)
            print("Tedade ERROR:", error_count)
            print("Tedade INFO:", info_count)
            print("Tedade WARNING:", warning_count)

        else:
            print("Hich logi baraye in tarikh peyda nashod.")

    elif choice == "3":

        if len(error_days) > 0:

            max_error = max(error_days.values())

            print("\nRoozi ke bishtarin error ra dashte:")

            for date, count in error_days.items():

                if count == max_error:
                    print("Tarikh:", date)
                    print("Tedade Error:", count)

        else:
            print("Hich errori vojod nadarad.")

    elif choice == "4":

        print("Barname be payan resid.")
        break

    else:
        print("Gozine eshtebah ast. Dobare talash konid.")
