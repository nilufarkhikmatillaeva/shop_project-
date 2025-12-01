# user - available cars and  change user's account
# admin - can see all information of other users'
# separate admin and driver manager


class User:
    def __init__(self, name, phone, seria, age):
        self.username = name
        self.phone = phone
        self.seria = seria
        self.age = age
        self.password = 0000
        self.is_active = True
        self.is_admin = False

    def edit(self):
        field = input(' 1.username\n 2.phone\n 3.age\n 4.password\n : ')
        new_field = input('new: ')
        if field == '1':
            self.username = new_field
        elif field == '2':
            self.phone = new_field
        elif field == '3':
            self.age = new_field
        elif field == '4':
            self.password = int(new_field)



u1 = User('ali','1234567', '0102',18,)

class Car:
    def __init__(self, model, brand, year, seria, ):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_active = True
class Order:
    def __init__(self,user_id,car_id,date_start,date_end):
        self.user_id =user_id
        self.car_id =car_id
        self.date_start =date_start
        self.date_end =date_end
        self.is_active = True

class Park:
    def __init__(self,title):
        self.title =title
        self.users  =[]
        self.cars  =[]
        self.orders  =[]

    def public_cars(self):
        count = 0
        for item in self.cars:
            if item.is_active:
                count+=1
                print(f'{count}. model: {item.model} brand: {item.brand}')

    def add_user(self):
        username = input("Enter Username: ")
        phone = input("Enter Phone: ")
        seria = input("Enter Seria: ")
        age = input("Enter Age: ")
        user = User(username,phone,seria,age)
        self.users.append(user)

    def view_users(self):
        count = 0
        for user in self.users:
           count += 1
           print(f'{count}. username: {user.username} phone: {user.phone} seria: {user.seria}')

    def add_car(self):
        model = input("Enter Model: ")
        brand = input("Enter Brand: ")
        year = input("Enter Year: ")
        seria = input("Enter Seria: ")
        car = Car(model,brand,year,seria)
        self.cars.append(car)



    def view_cars(self):
        count = 0
        for car in self.cars:
            count += 1
            print(f'{count}. model: {car.model} brand: {car.brand}')
    def finish_order(self, order_id):
        order = self.orders[order_id]
        car = self.cars[order.car_id]

        order.is_active = False
        car.is_active = True

        print(f"Order finished. Car {car.brand} {car.model} is now available.")

    def show_active_orders(self):
        print("\n--- ACTIVE ORDERS ---")
        for order in self.orders:
            if order.is_active:
                user = self.users[order.user_id]
                car = self.cars[order.car_id]
                print(f"{user.name} is using {car.brand} {car.model}")


    def login(self):
        name = input("Username: ")
        password = int(input("Password: "))
        count = 0
        for item in self.users:
            count += 1
            if item.username == name and item.password == password:
                return item,True
            else:
                if count == len(self.users):
                    return 0,False

park = Park("park1")
admin = User("admin", "1234567", "0102",18,)
admin.is_admin = True
park.users.append(admin)
park.users.append(u1)

def taxi_manager(p:Park,u:User):
    while True:
        kod = input(" 1.edit\n 2.public cars\n 3.break")
        if kod =="1":
            u.edit()
        elif kod == "2":
            p.public_cars()
        elif kod == "3":
            break

def admin_manager(p:Park,u:User):
    while True:
        kod = input(' 1.add user\n 2.add car\n 3.view users\n 4.view cars\n 5.exit\n :')
        if kod == "1":
            p.add_user()
        elif kod == '2':
            p.add_car()
        elif kod == '3':
            p.view_users()
        elif kod == '4':
            p.view_cars()
        elif kod == '5':
            break

def park_manager(p:Park):
    item = p.login()
    if item[1]:
        if item[0].is_admin:
            admin_manager(p,item[0])
        else:
            taxi_manager(p,item[0])
    else:
        print("Xato!")

park_manager(park)




