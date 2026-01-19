from collections import namedtuple
Student = namedtuple('Student', ['name', 'age', 'score'])
students = [
    Student("toxir", 20, 85),
    Student("bakir", 21, 72),
    Student("jalil", 19, 90),
    Student("sobir", 22, 78),
]

for s in students:
    if s.score > 80:
        print(s)

# 2
Product = namedtuple("Product", ["name", "price", "quantity"])
products = [
    Product("Telefon", 3000000, 1),
    Product("Quloqchin", 150000, 2),
    Product("Noutbuk", 60000, 1),
    Product("Sichqoncha", 80000, 1),
    Product("Klaviatura", 120000, 1)
]
for p in products:
    if p.price * p.quantity > 100000:
        print(p)

# 3
# person = namedtuple("person" , ["first_name","last_name","birth_year"])
# people = [
#     person ("toxir","toxirov",2002),
#     person("bakir","bakirov",2003),
#     person ("jalil", "jalilov",2001),
# ]
# max_year = person[1]

# 4
Flight = namedtuple("Flight", ["from_city","to_city","duration"])
Flight = [
    Flight ("Toshkent","Moskva", 3),
    Flight("Fargona ","Toshkent", 1),
    Flight("andijon","toshkent", 1),
]
for i in Flight:
    if i.duration > 2:
        print (i)

# 5
Movie = namedtuple("Movie", ["title", "rating", "year"])
movies = [
    Movie("Ustasi faranglar", 8.8, 2010),
    Movie("qasoskorlar", 8.6, 2013),
    Movie("mojiza", 8.1, 2021),
    Movie("Joker", 8.4, 2019),
    Movie("Avatar", 7.8, 2022)
]
for m in movies:
    if m.year > 2015 and m.rating >= 8:
        print(m)

# 6
numbers = [10, 25, 5, 40, 20]
max_value = max(numbers)
min_value = min(numbers)
average = sum(numbers) / len(numbers)
print("Eng katta:", max_value)
print("Eng kichik:", min_value)
print("O‘rtacha:", average)


# 7
# colors = ("red", "green", "blue", "yellow")
# index_blue = colors.index("blue")
# print(index_blue)
# colors.append("black")

# 8
text = "Salom 123, bugun dars juda qiziqarli 456"

letters = 0
digits = 0
spaces = 0

for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
print(letters)
print(digits)
print(spaces)

# 9
numbers = []
for i in range(1, 101):
    if i % 5 == 0 and i % 3 != 0:
        numbers.append(i)
print(numbers)


# 10

# 11
class EvenIterator:
    def __init__(self, start=1, end=20):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        while self.current <= self.end:
            num = self.current
            self.current += 1
            if num % 2 == 0:
                return num
        raise StopIteration
even_numbers = EvenIterator()

for n in even_numbers:
    print(n, end=" ")

# 12
class teskari_iterator:
    def __init__(self, data):
        self.data = data
        self.index = len(data) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0:
            raise StopIteration
        value = self.data[self.index]
        self.index -= 1
        return value

nums = [10, 20, 30]
teskari_iter = teskari_iterator(nums)

for n in teskari_iter:
    print(n, end=" ")

# 14
class ikkinchisini_qaytar:
    def __init__(self, data):
        self.data = data
        self.index = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += 2
        return value

nums = [10, 20, 30, 40, 50]
iter_ikki= ikkinchisini_qaytar(nums)

for n in iter_ikki:
    print(n, end=" ")
# 15
class PositiveIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.data):
            value = self.data[self.index]
            self.index += 1
            if value > 0:
                return value
        raise StopIteration

nums = [-3, 0, 5, -1, 10, -7, 2]
pos_iter = PositiveIterator(nums)

for n in pos_iter:
    print(n, end=" ")