class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "is eating.")


class Dog(Animal):

    def bark(self):
        print(self.name, "is barking.")


dog = Dog("Tommy")

dog.eat()
dog.bark()


#    =========Output Sir Ji========

# Tommy is eating.
# Tommy is barking.



class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Teacher(Person):

    def teach(self):
        print(self.name, "is teaching Python.")


teacher = Teacher("Sara", 30)

teacher.show()
teacher.teach()


#  =========Output Sir Ji========

# Name: Sara
# Age: 30
# Sara is teaching Python.



class Book:

    def __init__(self, title):
        self.title = title

    def details(self):
        print("Book:", self.title)


class LibraryBook(Book):

    def issue(self):
        print(self.title, "has been issued.")


book = LibraryBook("Python Basics")

book.details()
book.issue()


#  =========Output Sir Ji========

# Book: Python Basics
# Python Basics has been issued.




class Person:

    def __init__(self, name):
        self.name = name


class Student(Person):

    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)


student = Student("Ali", 101)

student.display()


#  =========Output Sir Ji========

# Name: Ali
# Roll No: 101