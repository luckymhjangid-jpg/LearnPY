class Student:
    def __init__(self,marks):
        self.marks = marks

    def __add__(self,other):
        return self.marks + other.marks

s1 = Student(10)
s2 = Student(20)
print("Total", s1 + s2)

class A:
    def __init__(self,a):
        self.a = a

    def __gt__(self,other):
        return self.a > other.a

ob1 = A(int(input("Enter number1:")))
ob2 = A(int(input("Enter number2:")))
if ob1 > ob2:
    print("GREATER THAN ")
else:
    print("LESS THAN")


class B:
    def __init__(self,b):
        self.b = b

    def __lt__(self,other):
       return  self.b < other.b


b1 = B(int(input("Enter number1:")))
b2 = B(int(input("Enter number2:")))

if b1 < b2:
    print("number1 is less than number2")
else:
    print("number2 is less than number1")




    


        