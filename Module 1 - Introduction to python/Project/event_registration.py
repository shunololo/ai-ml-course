"""Lagos Tech Week - Event Registration System"""

import csv


# ---------------------------------------------------------------- Phase 1
class Attendee:
    total_registered = 0

    def __init__(self, name, email, phone, ticket_type):
        self.name = name
        self.email = email
        self.phone = phone
        self.ticket_type = ticket_type
        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) — {self.ticket_type}"

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "ticket_type": self.ticket_type,
        }


class Session:
    def __init__(self, title, speaker, capacity):
        self.title = title
        self.speaker = speaker
        self.capacity = capacity
        self.attendees = []

    def __str__(self):
        return (f"{self.title} by {self.speaker} — "
                f"{len(self.attendees)}/{self.capacity} seats taken")

    def is_full(self):
        return len(self.attendees) >= self.capacity

    def available_seats(self):
        return self.capacity - len(self.attendees)

    def add_attendee(self, attendee):
        if attendee.email in self.attendees:
            print(f"{attendee.name} is already signed up for '{self.title}'.")
            return False
        if self.is_full():
            print(f"Sorry, '{self.title}' is full.")
            return False
        self.attendees.append(attendee.email)
        return True

    def remove_attendee(self, email):
        if email in self.attendees:
            self.attendees.remove(email)
            return True
        return False


# ---------------------------------------------------------------- Phase 2
def register_attendee(attendees):
    name = input("Full name: ").strip()
    email = input("Email: ").strip().lower()
    phone = input("Phone: ").strip()
    ticket_type = input("Ticket type (Regular/VIP): ").strip().capitalize()
    if ticket_type.upper() == "VIP":
        ticket_type = "VIP"

    if not name or not email or not phone:
        print("Name, email and phone are required.")
        return
    if ticket_type not in ("Regular", "VIP"):
        print("Ticket type must be 'Regular' or 'VIP'.")
        return
    if email in attendees:
        print(f"{email} is already registered.")
        return

    attendees[email] = Attendee(name, email, phone, ticket_type)
    print(f"Registered: {attendees[email]}")


def sign_up_for_session(attendees, sessions):
    email = input("Attendee email: ").strip().lower()
    if email not in attendees:
        print("No attendee found with that email. Register first.")
        return

    print("\nAvailable sessions:")
    for session in sessions.values():
        print(f"  - {session}")
    title = input("\nSession title: ").strip()

    match = next((s for t, s in sessions.items()
                  if t.lower() == title.lower()), None)
    if match is None:
        print("Session not found.")
        return

    if match.add_attendee(attendees[email]):
        print(f"{attendees[email].name} signed up for '{match.title}'.")


def search_attendee(attendees, query):
    query = query.lower()
    return [a for a in attendees.values()
            if query in a.name.lower() or query in a.email.lower()]


def find_attendee_sessions(sessions, email):
    return [title for title, s in sessions.items() if email in s.attendees]


# ---------------------------------------------------------------- Phase 3
def save_attendees(attendees, filename="attendees.csv"):
    fields = ["name", "email", "phone", "ticket_type"]
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for attendee in attendees.values():
            writer.writerow(attendee.to_dict())


def load_attendees(filename="attendees.csv"):
    attendees = {}
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                attendees[row["email"]] = Attendee(
                    row["name"], row["email"], row["phone"], row["ticket_type"]
                )
    except FileNotFoundError:
        return {}
    return attendees


def event_summary(sessions, attendees):
    print("\n" + "=" * 50)
    print("LAGOS TECH WEEK - EVENT SUMMARY")
    print("=" * 50)
    total_signups = 0
    for s in sessions.values():
        taken = len(s.attendees)
        total_signups += taken
        flag = "  [FULL]" if s.is_full() else ""
        print(f"{s.title} | {s.speaker} | {taken}/{s.capacity} seats{flag}")
    vip_count = sum(1 for a in attendees.values() if a.ticket_type == "VIP")
    print("-" * 50)
    print(f"Total registered attendees: {len(attendees)}")
    print(f"Total session sign-ups:     {total_signups}")
    print(f"VIP attendees:              {vip_count}")
    print("=" * 50)


def create_sessions():
    items = [
        Session("Intro to AI", "Dr. Bello", 30),
        Session("Fintech in Africa", "Ngozi Eze", 20),
        Session("Cybersecurity Essentials", "Tunde Adebayo", 2),
    ]
    return {s.title: s for s in items}


def main():
    attendees = load_attendees()
    sessions = create_sessions()

    while True:
        print("\n--- Lagos Tech Week ---")
        print("1) Register Attendee")
        print("2) Sign Up for Session")
        print("3) Search Attendee")
        print("4) Event Summary")
        print("5) Save & Exit")

        try:
            choice = int(input("Choose an option (1-5): "))
        except ValueError:
            print("Please enter a number from 1 to 5.")
            continue
        except (EOFError, KeyboardInterrupt):
            print("\nSaving and exiting...")
            save_attendees(attendees)
            break

        try:
            if choice == 1:
                register_attendee(attendees)
            elif choice == 2:
                sign_up_for_session(attendees, sessions)
            elif choice == 3:
                query = input("Search by name or email: ").strip()
                results = search_attendee(attendees, query)
                if not results:
                    print("No matches found.")
                for a in results:
                    booked = find_attendee_sessions(sessions, a.email)
                    print(f"{a} | Sessions: {', '.join(booked) or 'none'}")
            elif choice == 4:
                event_summary(sessions, attendees)
            elif choice == 5:
                save_attendees(attendees)
                print("Attendees saved. Goodbye!")
                break
            else:
                print("Invalid option. Choose 1-5.")
        except (EOFError, KeyboardInterrupt):
            print("\nInput cancelled.")


if __name__ == "__main__":
    main()
