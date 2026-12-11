# 1. Student Marks Validator
class student:
    def __init__(self,marks):
        self._marks= marks

    @property
    def marks_student(self):
        return self._marks
    @ marks_student.setter
    def marks_student(self,marks):
        if marks <0 or marks>100 :    
            print("invalid marks!  insert 0 to 100")
        else:
            self._marks = marks
s= student(85)
# s.marks_student=120
s.marks_student=92
print(s.marks_student)
