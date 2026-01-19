from collections import namedtuple
Student = namedtuple("Student",["id","name","lastname","birth_year"])
students = [
    (1, "Toxir","Toxirov",2000),
    (2, "Sobir","Sobirov",2002),
    (3, "Bakir","Bakirov", 2001),
    (4, "Jalil","jalilov",2003),
]

for student in students:
    st = Student(*student)
    print(st.id,st.name,st.lastname)



