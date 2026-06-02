class lop_12:
    def __init__(self, name_student, class_student, age_student):
        self.name = name_student
        self.class_student = class_student
        self.age = age_student

    def intro(self):
        return "Chào mừng đến lớp 12/" + self.class_student
    
lop_12_12 = lop_12("Quân", "12", "18")
print(lop_12_12.intro())
print("Tên của học sinh:", lop_12_12.name)
print("Lớp của học sinh:", lop_12_12.class_student)
print("Tuổi của học sinh:", lop_12_12.age)