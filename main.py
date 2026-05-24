class Person:
    address = "Kyrgyzstan" # атрибут класса
    count = 0              # атрибут класса

    def setup(self, name,surname):
        self.name = name          # атрибут экземпляра
        self.surname = surname    # атрибут экземпляра
        Person.count += 1

    def info(self): # self = obj_1
        print(self.name)
        print(self.surname)
        print(self.address)
        print(self.count)

obj_1 =Person()
obj_2 =Person()

print(obj_1.count)
print(obj_2.count)

obj_1.setup(name="Alice",surname="Bob")
obj_2.setup("Alice","Bob")

obj_1.info()
print("#" * 20)
obj_2.info()