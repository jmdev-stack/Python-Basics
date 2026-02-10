


class employee:
    def __init__(self, fullname, position, status, age):
        self.fullname = fullname
        self.position = position
        self.status = status
        self.age = age


    def work(self):
        print(self.fullname, "is working")


employee1 = employee("Ken Mwendazake", "MD", "Married", 32)
employee2 = employee("Jean Kamau", "Program Manager", "Single", 27)
employee3 = employee("Mark Doue", "Lecturer", "Unwanted", 29)

employee1 = employee("Ken Mwendazake", "MD", "Married", 32)
print(employee1.fullname, employee1.position, employee1.status, employee1.age)
employee1.work()