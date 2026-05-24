# Класс это структура данных,которая служит для описания объектов
class Person:
    name: str = "Rayana" # Свойства -> артибут
    age: int = 17 # Свойства -> артибут

    def sleep(self): # поведение -> метод
        print(f"{self.name} спит")

    def run(self):
        print(f"{self.name} running")


person_1 = Person()# first object
print(person_1.name)
print(person_1.age)
person_1.sleep()
person_1.run()

person_2 = Person()# second object
person_2.name = "Alex"
person_2.age = 18
print(person_2.name)
print(person_2.age)
person_2.sleep()
person_2.run()

print(person_1.name)