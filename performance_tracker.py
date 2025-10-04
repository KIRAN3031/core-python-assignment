class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average_marks(self):
        return round(sum(self.marks) / len(self.marks), 2)

def calculate_averages(students):
    averages = {}
    for name, marks in students.items():
        student = Student(name, marks)
        averages[name] = student.average_marks()
    return averages

def top_performer(averages):
    return max(averages, key=averages.get)

def input_students():
    students = {}
    print("Enter student names and their marks separated by spaces (type 'done' to finish):")
    while True:
        entry = input("Student and marks: ")
        if entry.lower() == 'done':
            break
        parts = entry.split()
        if len(parts) < 2:
            print("Please enter a name followed by marks (at least one).")
            continue
        name, *marks_str = parts
        try:
            marks = list(map(float, marks_str))
        except ValueError:
            print("Please enter valid numeric marks.")
            continue
        students[name] = marks
    return students

students = input_students()
average_marks = calculate_averages(students)
top_student = top_performer(average_marks)

print("Average Marks:", average_marks)
print("Top Performer:", top_student)
