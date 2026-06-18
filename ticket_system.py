import csv
import os
from collections import Counter

FILE_NAME = "tickets.csv"

FIELDNAMES = [
    "Ticket ID",
    "Title",
    "Category",
    "Priority",
    "Status",
    "Assigned To",
    "Date Created",
    "Resolution Notes"
]


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def create_ticket():
    ticket = {
        "Ticket ID": input("Enter Ticket ID: "),
        "Title": input("Enter Ticket Title: "),
        "Category": input("Enter Category: "),
        "Priority": input("Enter Priority (Low/Medium/High/Critical): "),
        "Status": input("Enter Status (Open/In Progress/Resolved/Closed): "),
        "Assigned To": input("Assign To: "),
        "Date Created": input("Enter Date Created (YYYY-MM-DD): "),
        "Resolution Notes": "Pending"
    }

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(ticket)

    print("Ticket created successfully.")


def view_tickets():
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(row)


def search_ticket():
    ticket_id = input("Enter Ticket ID to search: ")

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Ticket ID"] == ticket_id:
                print("\nTicket Found:")
                for key, value in row.items():
                    print(f"{key}: {value}")
                return

    print("Ticket not found.")


def update_status():
    ticket_id = input("Enter Ticket ID to update: ")
    new_status = input("Enter new status: ")

    tickets = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Ticket ID"] == ticket_id:
                row["Status"] = new_status
                found = True

            tickets.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(tickets)

    print("Ticket status updated." if found else "Ticket not found.")


def assign_ticket():
    ticket_id = input("Enter Ticket ID to assign: ")
    assigned_to = input("Assign To: ")

    tickets = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Ticket ID"] == ticket_id:
                row["Assigned To"] = assigned_to
                found = True

            tickets.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(tickets)

    print("Ticket assigned successfully." if found else "Ticket not found.")


def add_resolution_note():
    ticket_id = input("Enter Ticket ID: ")
    note = input("Enter resolution note: ")

    tickets = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Ticket ID"] == ticket_id:
                row["Resolution Notes"] = note
                found = True

            tickets.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(tickets)

    print("Resolution note added." if found else "Ticket not found.")


def ticket_summary():
    statuses = []
    priorities = []

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            statuses.append(row["Status"])
            priorities.append(row["Priority"])

    print("\nTicket Summary Report")

    print("\nBy Status:")
    for status, count in Counter(statuses).items():
        print(f"{status}: {count}")

    print("\nBy Priority:")
    for priority, count in Counter(priorities).items():
        print(f"{priority}: {count}")


def main():
    create_file()

    while True:
        print("\nIT Ticketing System")
        print("1. Create Ticket")
        print("2. View Tickets")
        print("3. Search Ticket")
        print("4. Update Ticket Status")
        print("5. Assign Ticket")
        print("6. Add Resolution Note")
        print("7. Ticket Summary Report")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            create_ticket()
        elif choice == "2":
            view_tickets()
        elif choice == "3":
            search_ticket()
        elif choice == "4":
            update_status()
        elif choice == "5":
            assign_ticket()
        elif choice == "6":
            add_resolution_note()
        elif choice == "7":
            ticket_summary()
        elif choice == "8":
            print("Goodbye.")
            break
        else:
            print("Invalid option.")


main()