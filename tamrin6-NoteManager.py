
while True:
    print("1- Sabte yaddasht")
    print("2- Namayeshe hame yaddasht ha")
    print("3- Khoroj")

    entekhab = input("Lotfan yek gozine entekhab konid: ")

    if entekhab == "1":
        yad = input("Yaddasht khod ra vared konid: ")

        # Baz kardan file baraye zakhire yaddasht jadid
        file = open("yaddasht.txt", "a", encoding="utf-8")
        file.write(yad + "\n")
        file.close()

        print("Yaddasht zakhire shod.")

    elif entekhab == "2":
        # Baz kardan file baraye khandeane yaddasht ha
        file = open("yaddasht.txt", "r", encoding="utf-8")
        matn = file.read()
        file.close()

        # Barresi mikonim ke file khali nabashad
        if matn == "":
            print("Hich yaddashti vojod nadarad.")
        else:
            print("Tamame yaddasht haye shoma:")
            print(matn)

    elif entekhab == "3":
        print("Khoroj az barname")
        break

    else:
        print("Gozine vared shode eshtebah ast.")
