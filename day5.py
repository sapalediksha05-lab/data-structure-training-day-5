#Reverse List
#Q- write a function to reverse the prder of elements in a list
# list = [1, 2, 3, 4, 5]
# print(list)
# print(list[::-1])
# if list == list[::-1]:
#      print("Palindrome list")
# else:
#      print("Not palindrome")

# class Student:
#     roll_no = 101 # data member
    

#     def studentsData(self): #method/ member function
#         print("Student information")


# obj = Student()
# print(obj.roll_no)
# obj.studentsData()

# class Demo:
#     def __init__(self):
#         print("I am constructure:")
#     def msg(self):
#         print("Hello class !")
# obj1 = Demo()
# #print(obj1)
# obj2=Demo()
# obj1.msg()


# class Hod:
#     def _init_(self): #constructure
#         self.name='prashant jha' #2 byte
#         self.age=53 #3 byte
#         self.empid=1001 #1 byte
#     def info(self): #instance method
#         print("My name is:", self.name)
#         print("My Age is:", self.age)
#         print("My emp id:", self.empid)    
# obj = Hod() #
# obj.info()

# class Hod:
#     def _init_(self,name,age,rollno):
#         self.name = name
#         self.age = age
#         self.rollno = rollno
#     def show(self):
#         print('name = ',self.name) 
#         print('age = ', self.age)
#         print('rollno = ', self.rollno)   
# obj = Hod('Arjun',45,101)
# obj.show()

# class New:
#           def __init__(self):
#                   self.a = 10
# obj1  = New()
# obj2  = New()
# obj3  = New()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# obj1.a=20
# print()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)


#declaring instance variable outside a class by using object

# class Student:
#     def __init__(self):
#         self.s_name ="diksha"
#         self.s_rollno =101

#     def getdata(self):
#         self.s_mb =2828282828

# obj = Student()
# obj.getdata()
# del obj.s_mb
# obj.s_branch ="cs"
# print(obj.__dict__)


# class New:
#     a = 10 #static var

#     def __init__(self):
#         self.name="prashant" #instance var

# Obj1 = New()
# Obj2 = New()
# Obj3 = New()
# print(Obj1.a)
# print(Obj2.a)
# print(Obj3.a)
# New.a = 50
# print(Obj1.a)
# print(Obj2.a)
# print(Obj3.a)

# import sys

# class CRUD:
#     def __init__(self):
#         print("Student Management System")
#         self.studentID=[]
#         self.studentName=[]
#         self.studentRollNo=[]
#         self.studentCity=[]
# def addStudent(self):
#     self.studentID.append(input("Enter student ID:"))
#     self.studentRollNo.append(input("Enter student Roll No:"))
#     self.studentName.append(input("Enter student Name:"))
#     self.studentCity.append(input("Enter student City:"))

# class Student:
#     def __init__(self, name, rollno, mob):
#         self.name= name  #instance variable
#         self.rollno= rollno
        # self.mob = mob

# class Student:
#     def __init__(self, name, rollno, mob):
#         self.name= name #instance variable
#         self.rollno= rollno
#         self.mob= mob
#     def display(self): #instance method
#         print(self.name," ",self.rollno, " ",self.mob)

# stud = Student("prashant", 1001, 2323232323)
# stud.display()

#static method
# class Student:

#     @staticmethod 
#     def get_personal_detail(firstname,lastname):
#         print("your personal detail=",firstname,lastname)

#     @staticmethod
#     def contact_detail(mob_no,rollno):
#         print("your contact detail=",mob_no,rollno)

# Student.get_personal_detail("diksha","sapale")
# Student.contact_detail(4545454545,1001)  

#single level inheritance
# class College: #parent class
#     def college_name(self): #member function of college
#         print("Modern College")

# class Student(College): #child class
#     def student_info(self): #member function
#         print("Name: diksha sapale")
#         print("Branch: mechanical")

# obj = Student()# object create child class
# obj.college_name()
# obj.student_info()

# #multilevel inheritance

# class College: 
#     def college_name(self):
#         print("Modern college")

# class Student(College):
#     def student_info(self):
#         print("Name: diksha sapale")
#         print("Branch: computer")

# class Exam(Student):
#     def subject(self):
#         print("Subject1: Design Engineering")
#         print("Subject2:Math")
#         print("Subject3: C-language")
# obj=Exam()
# obj.college_name()
# obj.student_info(
    
# )
# obj.subject()

# class SubjMarks:
#     math=int(input("Enter paper marks of math:"))
#     DE=int(input("Enter paper marks of designe Engineering:"))
#     C=int(input("Enter paper marks of C language:"))
#     english=int(input("Enter paper marks of english:"))
# class PractMarks:
#     cpract =int(input("Enter practicals marks of c language:"))   
# class Result(SubjMarks,PractMarks):
#     # print("if student pass in both=subject and p.ractical paper then pass")
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.C>=40 and self.english>=40 and self.cpract>=20:
#             print("pass")
#         else:
#             print("fail")
# obj=Result()
# obj.total()  

# class Principal:
#     def role(self):
#         print("i am managaing all activity of college")

# class Dean:
#     def role(self):
#         print('dean= i am decision taking person')

# class Hod:
#     def role(self):
#         print('HOD= i have responsibility of Techers and students')
# class faculty:
#     def role(self):
#         print('faculty= i have to complete syllabus')

# def func(obj):
#     obj.role()
# campus=[Principal(),Dean(),Hod(),faculty()]
# for obj in campus:
#     func(obj)



# class Arithmatic:
#     def add(self,a=None,b=None,c=None):
#         if a!=None and b!=None:
#             print(a+b)
#         elif a!=None and b!=None and c!=None:
#             print(a+b+c)
#         else:
#             print("enter atleast two argumment")

# obj = Arithmatic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)

# class Arithmatic:
#     def __init__(self):
#         print("There is no argument")
#     def __init__(self,a):
#         print("passing one argument")
#     def __init__(self,a,b):
#         print("passing two argument")
# obj = Arithmatic()
# obj = Arithmatic(10)
# obj = Arithmatic(2,2)


# class Rbi:
#     def home_loan(self):
#         print("Home Loan = 7.5")
#     def carloan(self):
#         print("car loan 8 %")

# class Sbi(Rbi):
#     def home_loan(self):
#         print("Sbi provides home loan =6.5  ")
    
#         super().home_loan()
# obj =Sbi()
# obj.home_loan()
    

# class Father:
#     def __init__(self):
#         print("Father:= i am allready at breakfast table")

# class Child(Father):
#     def _init_(self):
#         print("child:= i will be late for breakfast")
# obj = Child()



