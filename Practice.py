class Student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = grades
    
    def add_grade(self, grades):
        self.grades.append(grades)
        
    def average_grade(self):
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        print(f'Name: {self.name} \nEmail: {self.email} \nGrades: {self.grades}')
    
    def grades_tuple(self):
        return tuple(self.grades)
        
        
class Anthony(Student):
    def __init__(self, name, email, grades):
        super().__init__(name, email, grades)
        
         
        
anthony = Anthony('Anthony', 'anthony@example.com', [90, 86])
anthony.add_grade(88)
anthony.add_grade(92)
anthony.display_info()
anthony.grades_tuple()

grades = anthony.grades_tuple()

try:
    grades[1] = 100
except TypeError as e:
    print(f'Tuples are immutable: {e}') 
print(f'Average: {anthony.average_grade()}')


class Bella(Student):
    def __init__(self, name, email, grades):
        super().__init__(name, email, grades)
        
bella = Bella('Bella', 'bella832@example.com', [97, 89])
bella.add_grade(95)
bella.add_grade(91)
bella.display_info()
print(f'Average: {bella.average_grade()}')

class Charlie(Student):
    def __init__(self, name, email, grades):
        super().__init__(name, email, grades)
        
charlie = Charlie('Charlie', 'chaaarlie@example.com', [85, 93])
charlie.add_grade(94)
charlie.add_grade(87)
charlie.display_info()
print(f'Average: {charlie.average_grade()}')


def student_dict(students):
    student_map = {}
    for student in students:
        student_map[student.email] = student
    return student_map

students = student_dict([anthony, bella, charlie])

target_email = 'chaaarlie@example.com'

student = students.get(target_email)
if student:
    student.display_info()
else:
    print('Student not found.')
    

for student in [anthony, bella, charlie]:
    if student.grades:
        first_grade = student.grades[0]
        removed = student.grades.pop()
        last_grade = student.grades[-1]
        count = len(student.grades)
        print(f'{student.name} - First Grade: {first_grade}, Removed Grade: {removed}, Last Grade: {last_grade}, Count of Grades: {count}')
        
    else:
        print(f'{student.name} has no grades recorded.')
        
   
        
