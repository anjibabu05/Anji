db = []  # List to store student dictionaries


def manage():
    while True:
        action = input("\n1.Add 2.View 3.Search 4.Exit: ")

        if action == "1":
            db.append(
                {
                    "id": input("ID: "),
                    "name": input("Name: "),
                    "grade": input("Grade: "),
                }
            )
            print("Added!")

        elif action == "2":
            if not db:
                print("No students in the database.")
            for s in db:
                print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")

        elif action == "3":
            query = input("Enter ID, Name, or Grade to search: ").lower()
            found = False
            for s in db:
                if (
                    query == s["id"].lower()
                    or query == s["name"].lower()
                    or query == s["grade"].lower()
                ):
                    print(
                        f"Found! -> ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}"
                    )
                    found = True
            if not found:
                print("No matching student found.")

        elif action == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid Choice")


manage()