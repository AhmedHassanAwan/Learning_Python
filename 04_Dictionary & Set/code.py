# print("Dictionary & Set")

# Dictionary
# Dictionary data ko key : value pairs mein store karti hai.
# they are unordder changeable and donot allowed duplicate keys

# student = {
#     "name" :"Ahmed",
#     "age" :19,
#     "city" :"karachi",
#     "subject" :["urdu", "Eng" , "Math"],
#     "is_Adult" :True
# }
# print(student)
# # print(student["city"])  
# # print(student["subject"])



# # student["name"] = "ali" // value ko change karna 
# # student["lastname"] = "hassan"  // new value add karsakty hay 
# print(student)



#  nested Dictionary

# student = {
#     "name" :"ali",
#     "subject" : {
#         "phy" :50,
#         "chem" :80,
#         "math" :96
#     }
# }

# print(student)
# print(student["subject"])


# Dictionary ke important methods

student = {
    "name": "Ahmed",
    "age": 19,
    "city": "Karachi"
}

# print(student)

# keys() → Dictionary ki saari keys return karta hai.
# print(student.keys())

# values() → Dictionary ki saari values return karta hai.
# print(student.values())

# items() → Dictionary ke key-value pairs return karta hai.
# print(student.items())

# get() → Kisi key ki value return karta hai.
# Key exist na kare to error ke bajaye None return karta hai.
# print(student.get("city"))
# print(student.get("email"))

# [] → Direct key access karta hai.
# Key exist na kare to KeyError deta hai.
# print(student["name1"])

# update() → Existing value ko update karta hai ya new key-value pair add karta hai.
# student.update({"age": 16})

# print(student)

# pop() → Specific key aur uski value ko dictionary se remove karta hai.
# student.pop("city")
# print(student)

# clear() → Dictionary ki saari key-value pairs remove karke empty dictionary bana deta hai.
# student.clear()
# print(student)





#  Python Set
# Set kya hai?

# Set ek collection hai jo sirf unique values store karta hai.

# Set mein duplicate values nahi hoti.
# Set mein keys nahi hoti, sirf values hoti hain.
# Set unordered hota hai, yani values ka fixed order nahi hota.
# Set mutable hota hai, yani values add/remove kar sakte hain.
# Example:-
# my_set = {1, 2, 3, 4, 5, "hello", True, 22.2}

# Duplicate values automatically remove ho jati hain:
# numbers = {1, 2, 2, 3, 3, 4, 5, 5}

# print(numbers)

# Result:

# {1, 2, 3, 4, 5}

# 🛠️ Set Methods
# my_set = {1, 2, 3, 4, 5}

# 1. add() → ek value add karta hai
# my_set.add("hello")


# ➡️ Ek waqt mein sirf ek element add karta hai.

# 2. update() → multiple values add karta hai
# my_set.update([6, 7, 8])


# ➡️ Ek saath multiple elements add karta hai.


# 3. remove() → specific value remove karta hai
# my_set.remove(3)


# ➡️ 3 ko remove karega.

# ⚠️ Agar 3 set mein nahi hai to KeyError aayega.

# 4. clear() → sab values remove karta hai
# my_set.clear()


# ➡️ Set empty ho jayega:

# set()

# 5. pop() → ek value remove karta hai
# my_set.pop()


# ➡️ Set ka koi ek element remove karta hai.

# ⚠️ Hum specify nahi kar sakte ke kaunsi value remove ho.



# Methods:
# add()     → 1 value add
# update()  → multiple values add
# remove()  → specific value remove
# clear()   → all values remove
# pop()     → koi ek value remove




# set.union() kya karta hai?
# union() do ya zyada sets ki saari unique values ko mila deta hai.

# set1 = {1,2,3}
# set2 = {3,4,5}
# set3 = {3,4,5 , 6}


# result = set1.union(set2,set3)
# print("set1==>" , set1)
# print("set2==>" , set2)
# print("set3==>" , set3)

# print("result===>",result)


#set.intersection() kya karta hai?
# intersection() do ya zyada sets mein jo values common hoti hain, sirf unko return karta hai.

# set1 = {1,2,3,5}
# set2 = {3,4,5}

# result = set1.intersection(set2)
# print("result===>" , result)










#====> practice question 


# dictionary = {
#     "python" :"python is a programing language",
#     "Html" :"Html is a hyper text markup language",
#     "CSS" :"css is a cascading style sheets"
# }

# # print(dictionary)
# print(dictionary["python"])


