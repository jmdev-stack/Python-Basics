Age = 20      #integer
Weight = 90.45  #float
greeting = "Hello there" #string
isMammal = True  #Boolean

#Data structures  - Multiple elements in one variable
fruits = ["apple", "Grapes", "cherry"]   #List - ordered and changeable
courses = ["MIT", "cybersecurity", "Data science"] #Array
cars = ("Nissan","cadillac","Mercedes","Mazda") #tuple - ordered and unchangeable
Countries = {"Tanzania","India","Peru","Italy"}  #set - unordered and unchangeable
student = {
    "Firstname" : "Jeff",
    "course" : "MIT"
}


print("student is",Age, "years old")
print(Weight)
print("is animal a mammal?:", isMammal)
print(courses)
print(Countries)
print(fruits)


  #typecasting - converting one data type to another
print(float(Age) )
print(int(Weight))
