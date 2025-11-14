class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"Имя: {self.name}, возраст: {self.age}")

s = Student("Георгий", 18)
s.info()