
#student mark

class studentdata:
    def student_details(self):
        self.student_id =int(input("enter the id:"))
        self.student_name = input("enter the name:")
        self.student_rollno = int(input("enter the rollno:"))
        self.tamil_subject = int(input("enter the subject 1:"))
        self.english_subject = int(input("enter the subject 2:"))
        self.maths_subject = int(input("enter the subject 3:"))
        self.science_subject = int(input("enter the subject 4:"))
        self.social_subject = int(input("enter the subject 5:"))
        self.total_marks = (self.tamil_subject + self.english_subject + self.maths_subject + self.science_subject + self.social_subject)
        self.average_marks = self.total_marks / 5

    def display_student_details(self):
        print("student_id:" , self.student_id ,
              "name:" , self.student_name,
              "rollno:" , self.student_rollno ,
              "tamil_subject:" , self.tamil_subject ,
              "english_subject:" , self.english_subject,
              "maths_subject:" ,self.maths_subject ,
              "science_subject:" , self.science_subject ,
              "social_subject:" , self.social_subject ,
              "total:" , self.total_marks  ,
              "average:" ,  self.average_marks)

output1= studentdata()
output1.student_details()
output1.display_student_details()
