# Lagos Tech Week - Event Registration System

**python script**

## Brief

### Lagos Tech Week — Event Registration System

Build a Python script that manages attendee registration and session sign-ups for a tech conference.

## The Context

Lagos Tech Week is a 3-day conference at Landmark Centre, Victoria Island. The organisers currently manage registrations with Google Forms and WhatsApp — attendees miss sessions, seats get overbooked, and no one knows the final headcount until the day. You have been asked to build a proper registration system.

## What You Must Build

A single Python script (`event_registration.py`) that completes all three phases below.

### Phase 1 — Classes

Define two classes:

1. `Attendee` — with instance attributes: `name`, `email`, `phone`, `ticket_type` (`\"Regular\"` or `\"VIP\"`). Add a class attribute `total_registered` that increments each time an Attendee is created. Add a `__str__` method that returns a string like `\"Amara Okafor (amara@email.com) — VIP\"`. Add a `to_dict()` method that returns all attributes as a dictionary.
2. `Session` — with instance attributes: `title`, `speaker`, `capacity`, `attendees` (a list of emails, starts empty). Add a `__str__` method that returns a string like `\"Intro to AI by Dr. Bello — 12/30 seats taken\"`. Add an `is_full()` method that returns `True` if the session is at capacity. Add an `available_seats()` method that returns the number of remaining seats. Add an `add_attendee(attendee)` method that adds the attendee's email to the list — it must reject duplicates and reject sign-ups when the session is full, returning `True` on success and `False` on failure with a printed reason. Add a `remove_attendee(email)` method that removes the email and returns `True`, or returns `False` if not found.

### Phase 2 — Registration Functions

Write functions that operate on two dictionaries: `attendees` (email → Attendee) and `sessions` (title → Session).

1. `register_attendee(attendees)` — collects name, email, phone, and ticket type via `input()`, creates an Attendee, and adds it to the dict. Rejects duplicate emails.
2. `sign_up_for_session(attendees, sessions)` — asks for an email and a session title, then signs the attendee up using `add_attendee()`.
3. `search_attendee(attendees, query)` — searches by name or email using partial match (case-insensitive). Returns a list of matching Attendee objects.
4. `find_attendee_sessions(sessions, email)` — returns a list of session titles the attendee is signed up for.

### Phase 3 — Persistence, Report & Menu

1. `save_attendees(attendees, filename='attendees.csv')` — saves all attendees to a CSV file using `csv.DictWriter`.
2. `load_attendees(filename='attendees.csv')` — reads the CSV and returns an `email → Attendee` dict. Handles `FileNotFoundError` by returning an empty dict.
3. `event_summary(sessions, attendees)` — prints a formatted report showing each session's title, speaker, and enrolment (e.g. `25/30 seats`), marking full sessions with `[FULL]`. Below the session list, print: total registered attendees, total session sign-ups across all sessions, and VIP attendee count.
4. Main menu — a `while` loop with options: 1) Register Attendee, 2) Sign Up for Session, 3) Search Attendee, 4) Event Summary, 5) Save & Exit. Create at least 3 sessions with different speakers and capacities when the program starts. Load attendees from CSV on startup and save on exit. Wrap user input in `try/except`.

## Deliverable

A single file named `event_registration.py`.