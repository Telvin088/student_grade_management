import json

# fetch student data
studentName = input("Enter student's name: ")
studentCourse = input("Enter student's course: ")

# grade will be calculated based on student's marks
studentMarks = int(input("Enter student's Marks: "))
studentGrade = "A" if studentMarks >=80 and studentMarks <=100 else "B" if studentMarks >= 60 and studentMarks <= 79 else "C" if studentMarks >= 40 and studentMarks <= 59 else "D" if studentMarks >= 20 and studentMarks <= 39 else "Fail" if studentMarks >= 0 and studentMarks <= 19 else "Invalid Marks Entry!"

# create a Student object
class Student:
  def __init__(self, name, course, marks, grade):
    self.name = name
    self.course = course
    self.marks = marks
    self.grade = grade

  def __str__(self):
    return f"Name: {self.name}\nCourse: {self.course}\nMarks: {self.marks}\nGrade: {self.grade}"

# create a student instance
student = Student(studentName, studentCourse, studentMarks, studentGrade)
# debug
print(student)

# convert into dict
student_dict = {
  "name": studentName,
  "course": studentCourse,
  "marks": studentMarks,
  "grade": studentGrade
}

filename = "students.json"

try:
  with open(filename, 'r') as file:
    data = json.load(file)

except FileNotFoundError:
  data = []

# append student_dictionary to data list
data.append(student_dict)

# save the data in the students.json file
with open(filename, 'w') as file:
  json.dump(data, file, indent=2)
