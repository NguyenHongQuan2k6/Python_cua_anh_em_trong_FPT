from abc import ABC, abstractmethod
# Abstract class
class StudentManagement(ABC):
    @abstractmethod
    def get_student_details(self,student_id):
        pass

    @abstractmethod
    def calculate_grade_average(self,student_id):
        pass

# Concrete class implementing the abstract class:
class StudentDatabase(StudentManagement):
    def __init__(self):
        self.students = {
            "AI19b02":{"Name":"Nam","grades":[85,90,88]},
            "SE22B01":{"Name":"Mai","grades":[92,89,95]},
        }
    def get_student_details(self,student_id):
        student = self.students.get(student_id,None)
        if student:
            return f"Name:{student['Name']},Grades:{student['grades']}"
        else:
            return "Student not found"
    
    def calculate_grade_average(self, student_id):
        student = self.students.get(student_id,None)
        if student:
            return sum(student['grades'])/len(student['grades'])
        else:
            return "Student not found"
        
#Using the concrete class:
student_db = StudentDatabase()
#Get student details
print(student_db.get_student_details("AI19b02"))
#calculate grade average
print(f"grade average :{student_db.calculate_grade_average('AI19b02')}")