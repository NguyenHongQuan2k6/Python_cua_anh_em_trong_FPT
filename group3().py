from abc import ABC, abstractmethod

# Abstract class
class person(ABC):
    def __init__(self, name_person):
        self.name = name_person

    @abstractmethod
    def view_grades(self, event_manager):
        pass

# Admin
class admin(person):
    def __init__(self, name_person):
        super().__init__(name_person)

    def view_grades(self, event_manager):
        print(f"[Admin] {self.name} is viewing all events.")
        event_manager.show_all()

    def create_event(self, event_manager, name, information=None):
        event_manager.create_event(name, information)

    def update_event(self, event_manager, name, new_info):
        event_manager.update_event(name, new_info)

    def delete_event(self, event_manager, name):
        event_manager.delete_event(name)

# Manager
class manager_event(person):
    def __init__(self, name_person):
        super().__init__(name_person)

    def view_grades(self, event_manager):
        print(f"[Manager] {self.name} is viewing all events.")
        event_manager.show_all()

    def register_attendee(self, event_manager, name_event, attendee_name):
        event_manager.register(name_event, attendee_name)

# Visitor
class visitor(person):
    def __init__(self, name_person):
        super().__init__(name_person)
        self.joined_events = []

    def view_grades(self, event_manager):
        print(f"[Visitor] {self.name} is viewing joined events:")
        for event in self.joined_events:
            info = event_manager.get_event(event, hide_attendees=True)
            print(f"  - {event}: {info}")

    def register_event(self, event_manager, event_name):
        if event_manager.register(event_name, self.name):
            self.joined_events.append(event_name)

# Event system
class systems_event:
    def __init__(self):
        self.__event = {}

    def create_event(self, name, information=None):
        if name in self.__event:
            print(f"[!] Event '{name}' already exists.")
            return
        if information is None:
            information = {
                'timeline': None,
                'location': None,
                'attendees': [],
                'number limit': None
            }
        information['number'] = len(information['attendees'])
        self.__event[name] = information
        print(f"[+] Event '{name}' created.")

    def get_event(self, name, hide_attendees=False):
        info = self.__event.get(name, "don't have")
        if info == "don't have":
            return info
        if hide_attendees:
            return {
                'timeline': info['timeline'],
                'location': info['location'],
                'number': info['number'],
                'number limit': info['number limit']
            }
        return info

    def get_all_events(self):
        return self.__event.copy()

    def update_event(self, name, new_info):
        if name in self.__event:
            self.__event[name].update(new_info)
            self.__event[name]['number'] = len(self.__event[name].get('attendees', []))
            print(f"[~] Event '{name}' updated.")
        else:
            print(f"[!] Event '{name}' not found.")

    def delete_event(self, name):
        if name in self.__event:
            del self.__event[name]
            print(f"[-] Event '{name}' deleted.")
        else:
            print("[!] Don't have")

    def show_all(self):
        print("=== All Events ===")
        for name, info in self.__event.items():
            print(f"{name}: {info}")
        print("==================")

    def register(self, name_event, name_person):
        if name_event in self.__event:
            event = self.__event[name_event]
            if name_person in event['attendees']:
                print(f"[!] {name_person} already registered.")
                return False
            if event['number limit'] is not None and event['number'] >= event['number limit']:
                print("[!] This event is fully booked.")
                return False
            event['attendees'].append(name_person)
            event['number'] = len(event['attendees'])
            print(f"[+] {name_person} registered to '{name_event}'.")
            return True
        else:
            print("[!] Event does not exist.")
        return False

def main():
    system = systems_event()

    print("Welcome to Event System")
    role = input("Choose role (admin/manager/visitor): ").strip().lower()
    name = input("Enter your name: ")

    if role == "admin":
        user = admin(name)
        while True:
            print("\n--- Admin Menu ---")
            print("1. Create Event")
            print("2. Update Event")
            print("3. Delete Event")
            print("4. View All Events")
            print("5. Exit")
            choice = input("Your choice: ")

            if choice == '1':
                ename = input("Event name: ")
                timeline = input("Timeline: ")
                location = input("Location: ")
                while True:
                    try:
                        limit = int(input("Limit: "))
                        break
                    except ValueError:
                        print("[!] Please enter a valid number.")
                info = {
                    'timeline': timeline,
                    'location': location,
                    'attendees': [],
                    'number limit': limit
                }
                user.create_event(system, ename, info)

            elif choice == '2':
                ename = input("Event name to update: ")
                field = input("Field to update (timeline/location/limit): ")
                value = input("New value: ")
                if field == "limit":
                    try:
                        value = int(value)
                        field = "number limit"
                    except ValueError:
                        print("[!] Invalid number. Update canceled.")
                        continue
                user.update_event(system, ename, {field: value})

            elif choice == '3':
                ename = input("Event name to delete: ")
                user.delete_event(system, ename)

            elif choice == '4':
                user.view_grades(system)

            elif choice == '5':
                break

            else:
                print("Invalid choice.")

    elif role == "manager":
        user = manager_event(name)
        while True:
            print("\n--- Manager Menu ---")
            print("1. View All Events")
            print("2. Register attendee")
            print("3. Exit")
            choice = input("Your choice: ")

            if choice == '1':
                user.view_grades(system)

            elif choice == '2':
                ename = input("Event name: ")
                person_name = input("Attendee name: ")
                user.register_attendee(system, ename, person_name)

            elif choice == '3':
                break

            else:
                print("Invalid choice.")

    elif role == "visitor":
        user = visitor(name)
        while True:
            print("\n--- Visitor Menu ---")
            print("1. View My Events")
            print("2. Register to Event")
            print("3. Exit")
            choice = input("Your choice: ")

            if choice == '1':
                user.view_grades(system)

            elif choice == '2':
                ename = input("Event name to register: ")
                user.register_event(system, ename)

            elif choice == '3':
                break

            else:
                print("Invalid choice.")

    else:
        print("Unknown role!")

if __name__ == "__main__":
    main()
