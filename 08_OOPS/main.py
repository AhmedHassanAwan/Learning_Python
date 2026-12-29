print("hello python")


# simple syntax 

# class Person:
#     name = "ali"
#     age = 20
#     marks = 220

#     def my_fun(self):
#         print(f"hello ! my name is {self.name} I am {self.age} years old")


# p1 = Person()
# p1.my_fun()



# init 

                              # constructor
# class Person:
#     my_school = "ABC School"
#     def __init__(self , name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def my_fun(self):
#         print(f"my name is {self.name} I am {self.age} years olds")


# p1 = Person("ali" , 12 , 220)
# p2 = Person("hassan" , 23 , 230)
# p3 = Person("usman" , 45 , 320)

# # print(p1.name)
# # print(p1.age)
# # p1.my_fun()
# p1.my_fun()
# p2.my_fun()
# p1.my_fun()
# print(p3.my_school)


                                     # Methods

# Instance Method

# Class Method

# Static Method




# class Person:

#     # Class Attribute
#     my_School = "ABC School"

#     # Constructor
#     def __init__(self, name, age, marks):
#         # Instance Attributes
#         self.name = name
#         self.age = age
#         self.marks = marks

#     # Instance Method
#     def my_intro(self):
#         print(
#             f"My name is {self.name}. "
#             f"I am {self.age} years old. "
#             f"My total marks are {self.marks}."
#         )

#     # Class Method
#     @classmethod
#     def my_school(cls):
#         print(f"My School Name is {cls.my_School}")

#     # Static Method
#     @staticmethod
#     def welcome():
#         print("Welcome to Our School!")


# # Object Creation
# p1 = Person("Ali", 20, 220)
# p2 = Person("Hassan", 23, 230)
# p3 = Person("Usman", 25, 320)

# # Access Instance Methods
# p1.my_intro()
# p2.my_intro()
# p3.my_intro()

# # Access Class Method
# Person.my_school()

# # Access Static Method
# Person.welcome()

# # Access Class Attribute
# print(Person.my_School)

# # Access Object Attributes
# print(p1.name)
# print(p2.age)
# print(p3.marks)





                                      # OOPS 


# 1 . inheritance 

# class Father:

#     def money(self):
#         print("Father has money")

#     def car(self):
#         print("Father has a car")


# class Son(Father):

#     def mobile(self):
#         print("Son has a mobile")



# s1 = Son()

# s1.money()
# s1.car()

# s1.mobile()




# # 2. Polymorphism


# class Dog:

#     def eating(self):
#         print("Dog is eating")



# class Cat:

#     def eating(self):
#         print("Cat is eating")



# class Cow:

#     def eating(self):
#         print("Cow is eating")


# # Object Creation
# d1 = Dog()
# c1 = Cat()
# c2 = Cow()

# d1.eating()
# c1.eating()
# c2.eating()

# # Objects in List
# animals = [d1, c1, c2]


# # Loop
# for animal in animals:
#     animal.eating()



# 3. Encapsulation

# class BankAccount:

#     def __init__(self, balance):
#         self.__balance = balance


#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print("Amount deposited")
#         else:
#             print("Invalid Amount ")

#     def withdraw(self,amout):
#         if amout > 0 and amout <= self.__balance:
#             self.__balance -= amout
#             print("Amount deposited")
#         else:
#             print("Invalid Amount ")

#     def show_balance(self):
#         print("Balance:", self.__balance)


# # Object Creation
# account = BankAccount(5000)

# account.deposit(1000)
# account.show_balance()



# 4. Abstraction
# from abc import ABC, abstractmethod


# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


# class Dog(Animal):

#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):

#     def sound(self):
#         print("Cat meows")


# # Object Creation
# d1 = Dog()
# c1 = Cat()

# d1.sound()
# c1.sound()


