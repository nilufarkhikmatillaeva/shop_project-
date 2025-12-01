# class Person:
#     def __init__(self, name,phone,age):
#         self.name = name
#         self.phone = phone
#         self.age = age
#
#     def show(self):
#         print(f'name: {self.name} phone: {self.phone}')
#
# class Student(Person):
#     def __init__(self,name,phone,age,student_id,group_id):
#         Person.__init__(self,name,phone,age)
#         self.student_id = student_id
#         self.group_id = group_id
#
#     def show(self):
#         print(f'name: {self.name} student id: {self.student_id} group_id: {self.group_id}')
#
# p1=Person("ali","1234567",15)
# s1=Student("vali","1234568",20,38763,"n73")
# p1.show()
# s1.show()
# homework - 7:55pm

# add student to group, group to otm
# show groups of each otm
# show students of each group
# Edit otm name


class Student:
    def __init__(self, name, phone, age, email):
        self.name = name
        self.phone = phone
        self.age = age
        self.email = email


class Group:
    def __init__(self, title, profession):
        self.title = title
        self.profession = profession
        self.students = []

    def add_student(self):
        name = input('Name: ')
        phone = input('Phone: ')
        age = input('Age: ')
        email = input('Email: ')
        s=Student(name, phone, age, email)
        self.students.append(s)

    def view_students(self):
        count = 0
        for s in self.students:
            count+=1
            print(f'{count}.name: {s.name} phone: {s.phone} age: {s.age}')

    # def edit_student(self, index):
    #     n = input('Qaysi student malumoti ozgartirilsin?' )
    #     if n in self.students:
    #         print('Topildi!')
    #
    #         student = self.students[index]
    #
    #         new_name = input('Name: ')
    #         if new_name != student.name:
    #             student.name = new_name
    #
    #         new_phone = input('Phone: ')
    #         if new_phone != student.phone:
    #             student.phone = new_phone
    #
    #         new_age = input('Age: ')
    #         if new_age != student.age:
    #             student.age = new_age
    #
    #         new_email = input('Email: ')
    #         if new_email != student.email:
    #             student.email = new_email
    #
    #




class OTM:
    def __init__(self, title):
        self.title = title
        self.groups = []

    def add_group(self):
        title = input("Title:")
        profession = input("Profession:")
        group = Group(title, profession)
        self.groups.append(group)

    def view_groups(self):
        count = 0
        for g in self.groups:
            count+=1
            print(f'{count}. title:{g.title} profession:{g.profession} ')




class ERP:
    def __init__(self):
        self.title = 'ERP'
        self.otms = []

    def add_otm(self):
         title = input("Title:")
         otm = OTM(title)
         self.otms.append(otm)

    def view_otms(self):
        count = 0
        for item in self.otms:
            count+=1
            print(f'{count}.title: {item.title}')


erp = ERP()

def group_manager(group:Group):
    while True:
        kod = input(' 1. add student\n 2. view students\n 3. exit\n')
        if kod == '1':
            group.add_student()
        elif kod == '2':
            group.view_students()
        elif kod == '3':
            break

def otm_manager(otm:OTM):
    while True:
        kod = input(' 1. add group\n 2. view groups\n 3. data access\n 4. exit\n : ')
        if kod == '1':
            otm.add_group()
        elif kod == '2':
            print('----------')
            otm.view_groups()
            print('----------')
        elif kod == '3':
            print('----------')
            otm.view_groups()
            print('----------')
            index = int(input('group_id: '))
            group = otm.groups[index-1]
            group_manager(group)

            break



def erp_manager(ep: ERP):
    while True:
        kod = input(' 1. add otm\n 2. view otms\n 3. data access\n 4. exit\n: ')
        if kod == '1':
            ep.add_otm()
        elif kod == '2':
            print('---------')
            ep.view_otms()
            print('---------')
        elif kod == '3':
            print('---------')
            ep.view_otms()
            print('=========')
            index = int(input('otm_id: '))
            otm = erp.otms[index-1]
            otm_manager(otm)
        elif kod == '4':
            break
erp_manager(erp)



















