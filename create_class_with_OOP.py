class student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        print(f"student {self.name} (ID:{self.student_id}) has been created")

    def display_info(self):
        print(f"student {self.name}, ID:{self.student_id}")

    def __del__(self):
        print(f"Student {self.name} (ID:{self.student_id}) has been deleted")

print("Creating a student...")
student1 = student("Nam", "AI19b02")
student1.display_info()
print("Deleting the student...")
del student1
