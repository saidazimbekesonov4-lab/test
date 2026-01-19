from abc import ABC, abstractmethod
from tkinter.font import names


class Person(ABC):
    def __init__(self,name,last_name,birth_year,manzili):
        self.__name = name
        self.__last_name, = last_name,
        self.birth_year = birth_year
        self.manzili = manzili

    @property
    def name (self):
        return self.__name
    @name.setter
    def name(self,value):
        self.name = value
    @name.deleter
    def name (self):
        del self.name
    @property
    def last_name (self):
        return self.__last_name
    @last_name.setter
    def last_name (self,value):
        self.__last_name = value
    @last_name.deleter
    def last_name (self):
        del self.__last_name

    @abstractmethod
    def get_info (self):
        return f"{self.__name},{self.__last_name},{self.birth_year},{self.manzili}"


class Employee (Person):
    def __init__(self,name,last_name,birth_year,manzili,millati):
        super().__init__(name,last_name,birth_year,manzili)
        self.__millati = millati
    @property
    def millati (self):
        return self.__millati
    @millati.setter
    def millati (self,value):
        self.__millati = value
    @millati.deleter
    def millati (self):
        del self.__millati

    def get_info(self):
        pass

admin = Employee("toxir","toxirov", 2002, "fargona","Ozbek")
print(setattr(admin, "birth_year", 2000))
print(getattr(admin,"name"))
delattr(admin,"last_name")
print(hasattr(admin,"last_name"))



from abc import ABC,abstractmethod
class Course (ABC):
    def __init__(self,cours_name,duration,students,teacher):
        self.__cours_name = cours_name
        self.__duration = duration
        self.students = students
        self.teacher = teacher

    @property
    def cours_name (self):
        return self.__cours_name
    @cours_name.setter
    def cours_name (self,value):
        self.__cours_name = value
    @cours_name.deleter:
    def cours_name(self):
        del self.cours_name

    @abstractmethod
    def get_info (self):
        pass

class Online_course (Course):
    def __init__(self,cours_name,duration,students,teacher,platform):
        super().__init__(cours_name, duration,students,teacher)
        self.__platform = platform

    @property
    def platform (self):
        return self.__platform
    @platform.setter
    def platform (self,value):
        self.platform = value
    @platform.deleter
    def platform (self):
        del self.__platform


c1 = OnlineCourse(
    "Python Backend",
    3,
    ["Ali", "Vali"],
    "Aziz",
    "Udemy"
)

c2 = OnlineCourse(
    "Web Frontend",
    4,
    ["Sardor", "Jasmin"],
    "Kamola",
    "Coursera"
)

print(setattr(c1,"duration",4))
print(getattr(c1,"duration"))
delattr(c1,"students")
print (hasattr(c1,"students"))

print(setattr(c1,"duration",5))
print(getattr(c1,"duration"))
delattr(c1,"students")
print (hasattr(c1,"students"))