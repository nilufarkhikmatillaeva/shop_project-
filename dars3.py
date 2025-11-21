# class Card:
#     def __init__(self,owner,phone,seria,balance,password):
#         self.owner = owner
#         self.phone = phone
#         self.seria = seria
#         self.balance = balance
#
# class ATM:
#     def __init__(self,bank):
#         self.bank = bank
#         self.cards = []
#
#     def check_password(self):
#         seria_number = int(input("Enter seria number: "))
#         card = self.cards[seria_number]
#         if not card:
#             print("Karta mavjud emas")
#             return None
#         tries=0
#         while tries<3:
#             pin = input("Password kiriting: ")
#             if pin==card.password:
#                 print("Password togri")
#
#             else:
#                 tries+=1
#                 print("Password notogri",3-tries,"urinish qoldi")
#
#             print("Password notogri")
#             return None
#     def add_card(self):
#             owner = input('Owners name:')
#             seria = input('Seria:')
#             phone = input('Phone number:')
#             balance = input('Balance:')
#             password = input('Password:')
#             c=Card(owner,phone,seria,balance,password)
#             self.cards.append(c)
#
#     def view_cards(self):
#         for c in self.cards:
#             print(f'owner:{c.owner} phone:{c.phone}')
#
#     def edit_card(self):
#         card_number = int(input('Qaysi karta ozgartirilsin? '))
#
#
#         tries=0
#         while tries<3:
#             password = input('Password kiriting: ')
#             if password == c.password:
#                 print("Password togri")
#
#             else:
#                 tries += 1
#                 print("Password notogri", 3 - tries, "urinish qoldi")
#
#             print("Password notogri")
#             return None
#
#
#             for c in self.cards:
#                 if c.seria == card_number:
#                     print("Found card")
#
#                     new_seria = input('New seria')
#                     if c.seria != "":
#                         c.seria = new_seria
#
#                     new_owner = input('New owner')
#                     if c.owner != '':
#                         c.owner = new_owner
#
#                     new_phone = input('New phone')
#                     if c.phone != '':
#                         c.phone = new_phone
#
#                     new_balance = input('New balance')
#                     if c.balance != '':
#                         c.balance = new_balance
#
#                     new_password = input('New password')
#                     if c.password != '':
#                         c.password = new_password
#
#                     print("Card edited")
#                     return
#     def delete_card(self):
#         serial_number = int(input('Qaysi karta ochirilsin? '))
#         for c in self.cards:
#             if c.seria == serial_number:
#                 self.cards.remove(c)
#                 print("Karta ochirildi!")
#
#         print("Karta topilmadi")
#
#     def deposit(self):
#         card = input('Card number')
#         for c in self.cards:
#             if c.seria == card:
#                 amount = input('Amount: ')
#                 c.balance += amount
#
#     def withdraw(self):
#         card = input('Card number')
#         for c in self.cards:
#             if c.seria == card:
#                 amount = input('Amount: ')
#                 c.balance -= amount
#
#     def check_balance(self):
#         for c in self.cards:
#             if c.balance > 0:
#                 print(f'balance: {c.balance}')
#
# atm = ATM('Agrobank')
#
# def card_manager(bank:ATM):
#         while True:
#             kod = input(" 1.Add card \n 2.View cards \n 3.Edit card \n 4.Delete card \n 5.Deposit \n 6.Withdraw \n 7. Check balance \n 8. Exit \n tanlang: ")
#             if kod=="1":
#                 bank.add_card()
#             elif kod=="2":
#                 bank.view_cards()
#             elif kod=="3":
#                 bank.edit_card()
#             elif kod== "4":
#                 bank.delete_card()
#             elif kod=="5":
#                 bank.deposit()
#             elif kod=="6":
#                 bank.withdraw()
#             elif kod=="7":
#                 bank.check_balance()
#             elif kod=="8":
#                 break
#
# card_manager(atm)

# ----------------- CLASSES -----------------

class Product:
    def __init__(self, title, price, year):
        self.title = title
        self.price = price
        self.year = year
        self.type = type

class Phone(Product):
    def __init__(self, title, price, year, camera, memory):
        super().__init__(title, price, year)
        self.camera = camera
        self.memory = memory
        self.type = "Phone"


class Tv(Product):
    def __init__(self, title, price, year, screen_size, resolution):
        super().__init__(title, price, year)
        self.screen_size = screen_size
        self.resolution = resolution
        self.type = "TV"

class Computer(Product):
    def __init__(self, title, price, year, storage, cpu):
        super().__init__(title, price, year)
        self.storage = storage
        self.cpu = cpu
        self.type = "Computer"
# ----------------- SHOP CLASS -----------------

class Shop:
    def __init__(self, name):
        self.name = name
        self.baza = []

    # ------------------ PHONE ------------------
    def add_phone(self):
        title = input('Phone title: ')
        price = input('Phone price: ')
        year = input('Phone year: ')
        camera = input('Phone camera: ')
        memory = input('Memory: ')
        ph = Phone(title, price, year, camera, memory)
        self.baza.append(ph)

    def view_phones(self):
        for c in self.baza:
            if c.type == "Phone":
                print(f'Title: {c.title}  Price: {c.price}  Year: {c.year} ')

    def edit_phone(self):
        title = input('Qaysi tel ozgartirilsin ')
        for c in self.baza:
            if c.type == "Phone" and c.title == title:
                print('Found!')

                new_title = input('New title: ')
                if new_title != '':
                    c.title = new_title

                new_price = input('New price: ')
                if new_price != '':
                    c.price = new_price

                new_year = input('New year: ')
                if new_year != '':
                    c.year = new_year

                new_camera = input('New camera: ')
                if new_camera != '':
                    c.camera = new_camera

                new_memory = input('New memory: ')
                if new_memory != '':
                    c.memory = new_memory

                print("Tel ozgartirildi")
                return
        print("Phone topilmadi")

    def delete_phone(self):
        title = input('Qaysi tel ochirilsin ')
        for c in self.baza:
            if c.type == "Phone" and c.title == title:
                self.baza.remove(c)
                print("Tel ochirildi!")
                return
        print("Phone topilmadi")

    # ------------------ TV ------------------
    def add_tv(self):
        title = input('TV title: ')
        price = input('TV price: ')
        year = input('TV year: ')
        size = input('Screen size: ')
        resolution = input('Resolution: ')
        tv = Tv(title, price, year, size, resolution)
        self.baza.append(tv)

    def view_tvs(self):
        for c in self.baza:
            if c.type == "TV":
                print(f'Title: {c.title} | Price: {c.price} | Year: {c.year} ')

    def edit_tv(self):
        title = input('Qaysi tv ozgartirilsin ')
        for c in self.baza:
            if c.type == "TV" and c.title == title:
                print('Found!')

                new_title = input('New title: ')
                if new_title != '':
                    c.title = new_title

                new_price = input('New price: ')
                if new_price != '':
                    c.price = new_price

                new_year = input('New year: ')
                if new_year != '':
                    c.year = new_year

                new_size = input('New screen size: ')
                if new_size != '':
                    c.screen_size = new_size

                new_res = input('New resolution: ')
                if new_res != '':
                    c.resolution = new_res

                print("TV ozgartirildi")
                return
        print("TV topilmadi")

    def delete_tv(self):
        title = input('Qaysi tv ochirilsin ')
        for c in self.baza:
            if c.type == "TV" and c.title == title:
                self.baza.remove(c)
                print("TV ochirildi!")
                return
        print("TV topilmadi!")

    # ------------------ COMPUTER ------------------
    def add_computer(self):
        title = input('PC title: ')
        price = input('PC price: ')
        year = input('PC year: ')
        storage = input('Storage: ')
        cpu = input('CPU: ')
        pc = Computer(title, price, year, storage, cpu)
        self.baza.append(pc)

    def view_computers(self):
        for c in self.baza:
            if c.type == "Computer":
                print(f'Title: {c.title} | Price: {c.price} | Year: {c.year}')

    def edit_computer(self):
        title = input('Qaysi computer ozgartirilsin ')
        for c in self.baza:
            if c.type == "Computer" and c.title == title:
                print('Found!')

                new_title = input('New title: ')
                if new_title != '':
                    c.title = new_title

                new_price = input('New price: ')
                if new_price != '':
                    c.price = new_price

                new_year = input('New year: ')
                if new_year != '':
                    c.year = new_year

                new_storage = input('New storage: ')
                if new_storage != '':
                    c.storage = new_storage

                new_cpu = input('New CPU: ')
                if new_cpu != '':
                    c.cpu = new_cpu

                print("Computer ozgartirildi")
                return
        print("Computer topilmadi")

    def delete_computer(self):
        title = input('Qaysi computer ochirilsin ')
        for c in self.baza:
            if c.type == "Computer" and c.title == title:
                self.baza.remove(c)
                print("Computer ochirildi!")
                return
        print("Computer topilmadi")



# ----------------- MENU -----------------

def menu():
    shop = Shop("Korzinka")

    while True:
        print("\n === Korzinka SHOP MENU ===")
        print(" 1. Add Phone \n 2. View Phones \n 3. Edit Phone\n 4. Delete Phone")
        print(" 5. Add TV \n 6. View TVs \n 7. Edit TV \n 8. Delete TV")
        print(" 9. Add Computer \n 10. View Computers \n 11. Edit Computer \n 12. Delete Computer \n 13. Exit")

        choice = input("Tanlang: ")

        if choice == "1":
            shop.add_phone()
        elif choice == "2":
            shop.view_phones()
        elif choice == "3":
            shop.edit_phone()
        elif choice == "4":
            shop.delete_phone()

        elif choice == "5":
            shop.add_tv()
        elif choice == "6":
            shop.view_tvs()
        elif choice == "7":
            shop.edit_tv()
        elif choice == "8":
            shop.delete_tv()

        elif choice == "9":
            shop.add_computer()
        elif choice == "10":
            shop.view_computers()
        elif choice == "11":
            shop.edit_computer()
        elif choice == "12":
            shop.delete_computer()

        elif choice == "13":

            break


# ----------------- RUN -----------------
menu()















