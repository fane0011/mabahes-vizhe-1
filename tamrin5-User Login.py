
from datetime import datetime

default_logins = [
    {"user": "Ali", "time": "2026-11-29 08:00"},
    {"user": "Ali", "time": "2026-11-29 10:00"},
    {"user": "Ali", "time": "2026-11-29 14:00"},
    {"user": "Ali", "time": "2026-11-29 18:00"},
    {"user": "Sara", "time": "2026-11-29 09:00"},
    {"user": "Reza", "time": "2026-11-29 08:30"},
    {"user": "Reza", "time": "2026-11-29 12:00"},
    {"user": "Mina", "time": "2026-11-30 07:00"},
    {"user": "Mina", "time": "2026-11-30 08:00"},
    {"user": "Ali", "time": "2026-11-30 09:00"}
]

logins = []

while True:
    print("\n1. Pishfarz")
    print("2. Voroode etelaat jadid")

    choice = input("Entekhab konid: ")

    if choice == "1":
        logins = []

        for item in default_logins:
            logins.append({
                "user": item["user"],
                "time": datetime.strptime(
                    item["time"], "%Y-%m-%d %H:%M"
                )
            })

        break

    elif choice == "2":
        logins = []

        while True:
            user_name = input("Name karbar (0 baraye payan): ")

            if user_name == "0":
                break

            login_time = input("Login time (2026-11-30 14:25): ")

            try:
                time = datetime.strptime(
                    login_time, "%Y-%m-%d %H:%M"
                )

                logins.append({
                    "user": user_name,
                    "time": time
                })

            except ValueError:
                print("Format zaman eshtebah ast.")

        break

    else:
        print("Entekhab eshtebah ast.")

while True:
    print("\n1. Tedade login har karbar dar har rooz")
    print("2. Karbarane monhaser be fard har rooz")
    print("3. Karbarani ke faghat yek bar login karde and")
    print("4. Fasele zamani login karbarane bishtar az 3 bar")
    print("5. Namayeshe hame login ha")
    print("6. Khoroj")

    choice = input("Entekhab konid: ")

    if choice == "1":
        daily_count = {}

        for item in logins:
            day = item["time"].date()
            user = item["user"]

            if day not in daily_count:
                daily_count[day] = {}

            if user not in daily_count[day]:
                daily_count[day][user] = 0

            daily_count[day][user] += 1

        for day in daily_count:
            print("\nTarikh:", day)

            for user in daily_count[day]:
                print(user, "Tedad login:", daily_count[day][user])

    elif choice == "2":
        daily_users = {}

        for item in logins:
            day = item["time"].date()
            user = item["user"]

            if day not in daily_users:
                daily_users[day] = set()

            daily_users[day].add(user)

        for day in daily_users:
            print("\nTarikh:", day)
            print("Tedad karbaran:", len(daily_users[day]))
            print("List karbaran:", list(daily_users[day]))

    elif choice == "3":
        daily_count = {}

        for item in logins:
            day = item["time"].date()
            user = item["user"]

            if day not in daily_count:
                daily_count[day] = {}

            if user not in daily_count[day]:
                daily_count[day][user] = 0

            daily_count[day][user] += 1

        found = False

        for day in daily_count:
            for user in daily_count[day]:
                if daily_count[day][user] == 1:
                    print(day, user)
                    found = True

        if not found:
            print("Karbar vojod nadarad.")

    elif choice == "4":
        daily_times = {}

        for item in logins:
            day = item["time"].date()
            user = item["user"]

            if day not in daily_times:
                daily_times[day] = {}

            if user not in daily_times[day]:
                daily_times[day][user] = []

            daily_times[day][user].append(item["time"])

        found = False

        for day in daily_times:
            for user in daily_times[day]:
                if len(daily_times[day][user]) > 3:
                    times = sorted(daily_times[day][user])

                    print("\nTarikh:", day)
                    print("Karbar:", user)

                    for i in range(len(times) - 1):
                        difference = times[i + 1] - times[i]
                        print("Fasele zamani:", difference)

                    found = True

        if not found:
            print("Karbare bishtar az 3 login vojod nadarad.")

    elif choice == "5":
        for item in logins:
            print(item["user"], item["time"])

    elif choice == "6":
        break

    else:
        print("Entekhab eshtebah ast.")
