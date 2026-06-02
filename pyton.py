# Campus Event Management System with Role-Based Access
# Author: ChatGPT-generated - July 2025

import json
import os
from datetime import datetime

# ========== Models ==========
class User:
    def __init__(self, username, role):
        self.username = username
        self.role = role

class Event:
    def __init__(self, event_id, name, date, capacity, organizer):
        self.event_id = event_id
        self.name = name
        self.date = date  # format: YYYY-MM-DD
        self.capacity = capacity
        self.organizer = organizer
        self.attendees = []

    def to_dict(self):
        return {
            "event_id": self.event_id,
            "name": self.name,
            "date": self.date,
            "capacity": self.capacity,
            "organizer": self.organizer,
            "attendees": self.attendees
        }

# ========== Storage ==========
EVENTS_FILE = "events.json"

def load_events():
    if not os.path.exists(EVENTS_FILE):
        return []
    with open(EVENTS_FILE, 'r') as f:
        return [Event(**e) for e in json.load(f)]

def save_events(events):
    with open(EVENTS_FILE, 'w') as f:
        json.dump([e.to_dict() for e in events], f, indent=4)

# ========== Core Functions ==========
def add_event(events):
    event_id = input("Enter Event ID: ")
    name = input("Enter Event Name: ")
    date = input("Enter Event Date (YYYY-MM-DD): ")
    capacity = int(input("Enter Capacity: "))
    organizer = input("Enter Organizer Username: ")
    event = Event(event_id, name, date, capacity, organizer)
    events.append(event)
    print("Event added successfully!")

def delete_event(events):
    eid = input("Enter Event ID to delete: ")
    for e in events:
        if e.event_id == eid:
            events.remove(e)
            print("Event deleted.")
            return
    print("Event not found.")

def register_attendee(events, username):
    eid = input("Enter Event ID to register: ")
    for e in events:
        if e.event_id == eid:
            if username in e.attendees:
                print("Already registered!")
                return
            if len(e.attendees) >= e.capacity:
                print("Event full!")
                return
            e.attendees.append(username)
            print("Registration successful!")
            return
    print("Event not found.")

def view_events(events):
    print("\n--- All Events ---")
    for e in events:
        print(f"ID: {e.event_id}, Name: {e.name}, Date: {e.date}, Cap: {e.capacity}, Attending: {len(e.attendees)}")

def view_my_events(events, username):
    print("\n--- Your Registered Events ---")
    for e in events:
        if username in e.attendees:
            print(f"ID: {e.event_id}, Name: {e.name}, Date: {e.date}")

def statistics(events):
    total_attendees = sum(len(e.attendees) for e in events)
    if events:
        max_event = max(events, key=lambda e: len(e.attendees))
        min_event = min(events, key=lambda e: len(e.attendees))
        print(f"\nTotal attendees: {total_attendees}")
        print(f"Most attended: {max_event.name} ({len(max_event.attendees)} attendees)")
        print(f"Least attended: {min_event.name} ({len(min_event.attendees)} attendees)")
    else:
        print("No events available.")

# ========== Main Interface ==========
def main():
    events = load_events()
    print("Welcome to Campus Event Management System")
    username = input("Enter username: ")
    role = input("Enter role (admin/organizer/student): ")

    while True:
        print("\n--- MENU ---")
        if role == 'admin':
            print("1. Add Event\n2. Delete Event\n3. View Events\n4. Stats\n5. Save & Exit")
            choice = input("Choose: ")
            if choice == '1':
                add_event(events)
            elif choice == '2':
                delete_event(events)
            elif choice == '3':
                view_events(events)
            elif choice == '4':
                statistics(events)
            elif choice == '5':
                save_events(events)
                break

        elif role == 'organizer':
            print("1. View My Events\n2. Register Attendee\n3. Save & Exit")
            choice = input("Choose: ")
            if choice == '1':
                view_events([e for e in events if e.organizer == username])
            elif choice == '2':
                register_attendee(events, input("Enter attendee name: "))
            elif choice == '3':
                save_events(events)
                break

        elif role == 'student':
            print("1. View Events\n2. Register\n3. My Events\n4. Save & Exit")
            choice = input("Choose: ")
            if choice == '1':
                view_events(events)
            elif choice == '2':
                register_attendee(events, username)
            elif choice == '3':
                view_my_events(events, username)
            elif choice == '4':
                save_events(events)
                break
        else:
            print("Invalid role!")
            break

if __name__ == "__main__":
    main()
