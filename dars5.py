# class Car:
#     def __init__(self, model, number):
#         self.model = model
#         self.number = number
#         self.status = False
#         self.driver = None
#
#     def __str__(self):
#         holat = "Ijarada" if self.status else "Bo'sh"
#         driver = self.driver.name if self.driver else "Yo'q"
#         return f"{self.model} | {self.number} | {holat} | Haydovchi: {driver}"
#
#
# class Driver:
#     def __init__(self, name, phone):
#         self.name = name
#         self.phone = phone
#         self.is_busy = False
#         self.car = None
#
#     def __str__(self):
#         holat = "Band" if self.is_busy else "Bo'sh"
#         car = self.car.model if self.car else "Yo'q"
#         return f"{self.name} | {self.phone} | {holat} | Mashina: {car}"
#
#
# cars = []
# drivers = []
#
# while True:
#     print("""
# 1. Mashina qo'shish
# 2. Haydovchi qo'shish
# 3. Mashinani haydovchiga berish
# 4. Mashinani qaytarish
# 5. Mashinalar ro'yxati
# 6. Haydovchilar ro'yxati
# 7. Chiqish
#     """)
#
#     tanlov = input("Tanlov: ")
#
#
#     if tanlov == "1":
#         model = input("Model: ")
#         number = input("Raqam: ")
#         cars.append(Car(model, number))
#         print("Mashina qo'shildi!\n")
#
#
#     elif tanlov == "2":
#         name = input("Ism: ")
#         phone = input("Telefon: ")
#         drivers.append(Driver(name, phone))
#         print("Haydovchi qo'shildi!\n")
#
#
#     elif tanlov == "3":
#         dname = input("Haydovchi ismi: ")
#         number = input("Mashina raqami: ")
#
#         driver = next((d for d in drivers if d.name == dname), None)
#         car = next((c for c in cars if c.number == number), None)
#
#         if not driver:
#             print("Haydovchi topilmadi!\n")
#             continue
#         if not car:
#             print("Mashina topilmadi!\n")
#             continue
#         if driver.is_busy:
#             print("Bu haydovchi band!\n")
#             continue
#         if car.status:
#             print("Bu mashina band!\n")
#             continue
#
#         driver.is_busy = True
#         driver.car = car
#         car.status = True
#         car.driver = driver
#
#         print("Mashina haydovchiga berildi!\n")
#
#
#     elif tanlov == "4":
#         dname = input("Haydovchi ismi: ")
#         driver = next((d for d in drivers if d.name == dname), None)
#
#         if not driver:
#             print("Haydovchi topilmadi!\n")
#             continue
#         if not driver.is_busy:
#             print("U band emas!\n")
#             continue
#
#         car = driver.car
#
#         driver.is_busy = False
#         driver.car = None
#         car.status = False
#         car.driver = None
#
#         print("Mashina qaytarildi!\n")
#
#
#     elif tanlov == "5":
#         print("\n--- Mashinalar ---")
#         for c in cars:
#             print(c)
#         print()
#
#
#     elif tanlov == "6":
#         print("\n--- Haydovchilar ---")
#         for d in drivers:
#             print(d)
#         print()
#
#
#     elif tanlov == "7":
#         print("Dastur tugadi.")
#         break
#
#     else:
#         print("Noto'g'ri tanlov!\n")
#

class User:
    def __init__(self, name, phone, seria, age,password):
        self.username = name
        self.phone = phone
        self.seria = seria
        self.age = age
        self.password = password
        self.is_active = True


class Car:
    def __init__(self, model, brand, year, seria):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_active = True  # True = available, False = rented


class Order:
    def __init__(self, user_id, car_id, date_start, date_end):
        self.user_id = user_id
        self.car_id = car_id
        self.date_start = date_start
        self.date_end = date_end
        self.is_active = True  # True = active order, False = finished


class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []

    def login(self):
        name = input("Enter your username: ")
        password = input("Enter your password: ")
        for item in self.users:
            if item.username == name and item.password == password:
                return item, True

        return 1, False






    def add_user(self, user):
        self.users.append(user)

    # add car
    def add_car(self, car):
        self.cars.append(car)

    def create_order(self, user_id, car_id, date_start, date_end):
        car = self.cars[car_id]
        user = self.users[user_id]

        if not car.is_active:
            print(" This car is not available!")
            return

        car.is_active = False

        order = Order(user_id, car_id, date_start, date_end)
        self.orders.append(order)

        print(f"Order created! {user.name} is using {car.brand} {car.model}")

    def finish_order(self, order_id):
        order = self.orders[order_id]
        car = self.cars[order.car_id]

        order.is_active = False
        car.is_active = True

        print(f"Order finished. Car {car.brand} {car.model} is now available.")

    def show_users(self):
        print("\n--- USERS (DRIVERS) ---")
        for i, user in enumerate(self.users):
            print(f"{i}. {user.name} — {user.phone}")

    def show_cars(self):
        print("\n--- CARS ---")
        for i, car in enumerate(self.cars):
            status = "Available" if car.is_active else "Not Available"
            print(f"{i}. {car.brand} {car.model} ({car.year}) — {status}")

    def show_active_orders(self):
        print("\n--- ACTIVE ORDERS ---")
        for order in self.orders:
            if order.is_active:
                user = self.users[order.user_id]
                car = self.cars[order.car_id]
                print(f"{user.name} is using {car.brand} {car.model}")

park = Park("Park1")
admin = User("admin", "123", "2020", "123456",'0000')
def park_manager(p:Park):
    user = p.login()
    if user.is_admin:
        print('admin account')

    else:
        print('driver account')

park_manager(park)


