# Malumot va metodni bitta birlikda ifodalash encapsulation deyiladi

class Person:
    def __init__(self, name, phone, age, seria):
        self.name = name
        self.phone = phone
        self.age = age
        self.__seria = seria


    def show(self):
        print(f'name: {self.name}, python: {self.phone}, seria: {self.__seria}')
    @property
    def info(self):
        return self.__seria
    @info.setter
    def info(self, new_seria):
        if type(new_seria) == int:
            self.__seria = new_seria

        else:
            print('seria must be an integer')

p1 = Person('ali',12345678,17,38763)
# print(p1.info())
# p1.info(34856)
# print(p1.info())
# p1.show()
print(p1.info)
p1.info = 35363
print(p1.info)


