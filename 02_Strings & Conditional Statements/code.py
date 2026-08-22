# print("hello world")

# str1 = "This is a string"
# str2 = "Ahmed Hassan"
# str3 = """this is a string"""
# print(str1)
# print(str2)
# print(str3)


# \n  is ka matlab hay kay line ko brak karna hay 
# str1 = "this is a string \n we are createing in python"
# print(str1)



# Concatenating text strings


# str1 = "hello"
# str2 = "world"

# res = str1+ " " +str2
# print(res)
# print(len(res))



# age = 29

# print("My age is " + str(age))  ha is number ko str may convert karsakty hhay 
 
# print("My age is " + age )  is may error ay ga String + Number nahi kar sakte 


# print("The sum of 2 plus 2 is " + "4")
# print("The sum of 2 plus 2 is " + 4)


# string function

# str = "I am learning python"
# str1 = "i am a coder"

# print(str.endswith("on"))  end may kia ya words hay ya nahi retun true ya false
# print(str1.capitalize())  String ka first character/letter capital karta hai aur baqi letters lowercase kar deta hai.
# print(str.replace("python" , "javascript"))  
# print(str.find("n"))   fing karta hay koi b character ko or ya index say start karta hay yani 0 say agr koi value na milay to -1 retutn karta hay 

# print(str.count("m"))   ya check karta ay kay wo workds ya letter kitni bar acesas karta hay 





# practice question


# # name = input("Enter your name:")
# # print(name)
# # print(len(name))


# str = "I bought a shirt for $20 and shoes for $50. The total was $70."
# print(str.count("$"))





# Condition statements 

# age = 15

# if(age >=18):
#     print("You can vote")
# else:
#     print("Your can not vote")


# marks = 75

# if marks >= 80:
#     print("A")

# elif marks >= 60:
#     print("B")

# elif marks >= 50:
#     print("C")

# else:
#     print("F")





# number  =  int(input("Enter your any number:"))

# rem = number % 2

# if (rem == 0):
#     print("Even ===>" , number)
# else: 
#     print("ODD ===>" , number)



 




# num = int(input("Enter any number:"))


# if num > 0 : 
#     print("Positive ===>" ,num)
# elif num < 0:
#     print("Negative ===>" , num)
# else:
#     print("Zero ===>" , num)    





# Testing sets of conditions
#  and ka matlab hahyy kay dono condion true lazmi hony chay agr aik b false hoo ga to out put flse may ay gay 
#  or ka matlab hay kay koii b 1 condition tru hooo gay output tru ajay ga 


# age = 18
# marks = 7
 

# if age >=18 and marks >=65:
#     print("Eligible")
# else:
#     print("Not Eligible")


# days = "monday"

# if days == "sunday" or days == "saturday" : 
#     print("weekend")
# else:
#     print("not weekend")



# nested conditon

# card_valid = True
# pin_correct = True

# if card_valid:
#     print("Card accepted")

#     if pin_correct:
#         print("PIN accepted")
#         print("Welcome!")

#     else:
#         print("Wrong PIN")

# else:
#     print("Invalid card")