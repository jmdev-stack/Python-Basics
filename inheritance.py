#parent class/Super class/Base class

class Animal:
    isMammal = True

    def speak(self):
        print("Animal is Speaking")

    def move(self):
        print("Animal is Moving")

#Child class/Sub class/Derived class
class cat(Animal):
    def sound(self):
        print("Cat is Meowing`")

    def climb(self):
        print("Cat is Climbing")


class horse:
    hastail = True


    def neigh(self):
        print("Horse is Neighing")

a = Animal()
c = cat()
h = horse()

