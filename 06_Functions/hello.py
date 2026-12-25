print('hello function')

# basic syntax fun 

# def greet():
#     print("hello worlds")

# greet() 


# userinput = input("Enter your name: ")
# def say_hello():
#     print(f'Hello {userinput} , Welcome to Python Jounrney! ')


# say_hello()



# def hello(name, age, city):
#     # name, age, city → Parameters
#     print(f"Hi, my name is {name} and I am {age} years old. I am from {city}")


# hello("Ahmed", 12, "Karachi")
# # "Ahmed", 12, "Karachi" → Arguments






# def person(name,age):
#     print(name,age)



# # person("ahmed" , 12)
# # person(12,"ahmed")
# # person(name="ali" , age=20)



# Default parameter


# def person(name, age=20):
#     print(name, age)


# person("ahmed")  # age will take default value 20



# Mixing positional and keyword arguments


# def person(name, age, city):
#     print(name, age, city)

# person("Ali", age=20, city="Karachi")
# # "Ali" → positional argument
# # age=20 → keyword argument
# # city="Karachi" → keyword argument

# # Positional argument pehle aata hai, keyword argument baad mein.



# def say_hello(**kwarge):
#     for key, value in kwarge.items():
#         print(f"{key} => {value}")
# say_hello(name="ahmed" , age=19)


# using **kwargs is good when you dont know how many argument will pass




# Using functions as variables


# def great():
#     # print("hello world")
#     return "hello world"


# x = great()
# print(x)



# Functions: Local vs. global variable

# def my_fun():
#     name = "ali" #local variable
#     print(name)
    


# my_fun()



# name = "Ali" #2. Global Variable

# def person():
#     print(name)

# person()


# print(name)




# name = "Ali"       # Global

# def person():
#     age = 20       # Local
    
#     print(name)
#     print(age)

# person()



# print("name" , name)
# print("age" , age)






#Recursion

def recuriosn(n):
    if n == 0: # base case
        return
    print(n)
    recuriosn(n-1)

recuriosn(6)