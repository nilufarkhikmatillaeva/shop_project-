class Car:
    def __init__(self, model, number):
        self.model = model
        self.number = number
        self.status = False
        self.driver = None

    def __str__(self):
        holat = "Ijarada" if self.status else "Bo'sh"
        driver = self.driver.name if self.driver else "Yo'q"
        return f"{self.model} | {self.number} | {holat} | Haydovchi: {driver}"


class Driver:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.is_busy = False
        self.car = None

    def __str__(self):
        holat = "Band" if self.is_busy else "Bo'sh"
        car = self.car.model if self.car else "Yo'q"
        return f"{self.name} | {self.phone} | {holat} | Mashina: {car}"


cars = []
drivers = []

while True:
    print("""
1. Mashina qo'shish
2. Haydovchi qo'shish
3. Mashinani haydovchiga berish
4. Mashinani qaytarish
5. Mashinalar ro'yxati
6. Haydovchilar ro'yxati
7. Chiqish
    """)

    tanlov = input("Tanlov: ")


    if tanlov == "1":
        model = input("Model: ")
        number = input("Raqam: ")
        cars.append(Car(model, number))
        print("Mashina qo'shildi!\n")


    elif tanlov == "2":
        name = input("Ism: ")
        phone = input("Telefon: ")
        drivers.append(Driver(name, phone))
        print("Haydovchi qo'shildi!\n")


    elif tanlov == "3":
        dname = input("Haydovchi ismi: ")
        number = input("Mashina raqami: ")

        driver = next((d for d in drivers if d.name == dname), None)
        car = next((c for c in cars if c.number == number), None)

        if not driver:
            print("Haydovchi topilmadi!\n")
            continue
        if not car:
            print("Mashina topilmadi!\n")
            continue
        if driver.is_busy:
            print("Bu haydovchi band!\n")
            continue
        if car.status:
            print("Bu mashina band!\n")
            continue

        driver.is_busy = True
        driver.car = car
        car.status = True
        car.driver = driver

        print("Mashina haydovchiga berildi!\n")


    elif tanlov == "4":
        dname = input("Haydovchi ismi: ")
        driver = next((d for d in drivers if d.name == dname), None)

        if not driver:
            print("Haydovchi topilmadi!\n")
            continue
        if not driver.is_busy:
            print("U band emas!\n")
            continue

        car = driver.car

        driver.is_busy = False
        driver.car = None
        car.status = False
        car.driver = None

        print("Mashina qaytarildi!\n")


    elif tanlov == "5":
        print("\n--- Mashinalar ---")
        for c in cars:
            print(c)
        print()


    elif tanlov == "6":
        print("\n--- Haydovchilar ---")
        for d in drivers:
            print(d)
        print()


    elif tanlov == "7":
        print("Dastur tugadi.")
        break

    else:
        print("Noto'g'ri tanlov!\n")
