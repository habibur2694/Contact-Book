import csv
import os

FILE_NAME = "../data/contacts.csv"


# -----------------------------
# Create CSV File
# -----------------------------
def initialize_file():
    os.makedirs(os.path.dirname(FILE_NAME), exist_ok=True)

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "Phone", "Email"])


# -----------------------------
# Add Contact
# -----------------------------
def add_contact():
    name = input("Enter Name : ").strip()
    phone = input("Enter Phone: ").strip()
    email = input("Enter Email: ").strip()

    if not name or not phone or not email:
        print("❌ All fields are required.\n")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, phone, email])

    print("✅ Contact Added Successfully!\n")


# -----------------------------
# View Contacts
# -----------------------------
def view_contacts():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        print("\n========== CONTACT LIST ==========")

        count = 0

        for row in reader:
            count += 1
            print(f"{count}.")
            print("Name :", row[0])
            print("Phone:", row[1])
            print("Email:", row[2])
            print("-" * 30)

        if count == 0:
            print("No Contacts Found.")

        print()


# -----------------------------
# Search Contact
# -----------------------------
def search_contact():
    keyword = input("Enter Name: ").lower()

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:

            if keyword in row[0].lower():

                found = True

                print("\nContact Found")

                print("Name :", row[0])
                print("Phone:", row[1])
                print("Email:", row[2])

    if not found:
        print("❌ Contact Not Found.")


# -----------------------------
# Update Contact
# -----------------------------
def update_contact():

    target = input("Enter Contact Name: ")

    rows = []

    updated = False

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        rows = list(reader)

    for i in range(1, len(rows)):

        if rows[i][0].lower() == target.lower():

            print("Leave Blank = Keep Old Value")

            new_name = input(f"Name ({rows[i][0]}): ")

            new_phone = input(f"Phone ({rows[i][1]}): ")

            new_email = input(f"Email ({rows[i][2]}): ")

            if new_name:
                rows[i][0] = new_name

            if new_phone:
                rows[i][1] = new_phone

            if new_email:
                rows[i][2] = new_email

            updated = True

            break

    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(rows)

    if updated:

        print("✅ Contact Updated Successfully")

    else:

        print("❌ Contact Not Found")


# -----------------------------
# Delete Contact
# -----------------------------
def delete_contact():

    target = input("Enter Contact Name: ")

    rows = []

    deleted = False

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        rows = list(reader)

    new_rows = [rows[0]]

    for row in rows[1:]:

        if row[0].lower() == target.lower():

            deleted = True

        else:

            new_rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(new_rows)

    if deleted:

        print("✅ Contact Deleted Successfully")

    else:

        print("❌ Contact Not Found")


# -----------------------------
# Main Menu
# -----------------------------
def menu():

    initialize_file()

    while True:

        print("\n" + "=" * 40)
        print("      📒 CONTACT BOOK")
        print("=" * 40)

        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nChoose Option: ")

        try:

            if choice == "1":
                add_contact()

            elif choice == "2":
                view_contacts()

            elif choice == "3":
                search_contact()

            elif choice == "4":
                update_contact()

            elif choice == "5":
                delete_contact()

            elif choice == "6":

                print("👋 Thank You!")

                break

            else:

                print("❌ Invalid Choice")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    menu()