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

# Hệ thống sự kiện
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
# Tạo hệ thống
system = systems_event()

# Tạo người dùng
admin_user = admin("Alice")
manager_user = manager_event("Bob")
visitor_user = visitor("Charlie")

# Admin tạo sự kiện
admin_user.create_event(system, "Tech Talk", {
    'timeline': "2025-08-01",
    'location': "Hall A",
    'attendees': [],
    'number limit': 2
})

admin_user.create_event(system, "AI Workshop")  # Không truyền info → tạo mặc định

# Admin xem tất cả sự kiện
admin_user.view_grades(system)

# Visitor đăng ký
visitor_user.register_event(system, "Tech Talk")
visitor_user.register_event(system, "AI Workshop")

# Visitor xem sự kiện đã tham gia
visitor_user.view_grades(system)

# Manager đăng ký người khác
manager_user.register_attendee(system, "Tech Talk", "David")

# Thử đăng ký quá số lượng
manager_user.register_attendee(system, "Tech Talk", "Eve")

# Manager xem toàn bộ sự kiện
manager_user.view_grades(system)

# Admin cập nhật sự kiện
admin_user.update_event(system, "AI Workshop", {
    'timeline': "2025-08-15",
    'location': "Room B",
    'attendees': [],
    'number limit': 10
})

# Admin xoá sự kiện
admin_user.delete_event(system, "Tech Talk")

# Xem lại tất cả sau khi xoá
admin_user.view_grades(system)