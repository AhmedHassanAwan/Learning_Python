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

print(student)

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
student.update({"age": 16})

print(student)

# pop() → Specific key aur uski value ko dictionary se remove karta hai.
# student.pop("city")
# print(student)

# clear() → Dictionary ki saari key-value pairs remove karke empty dictionary bana deta hai.
# student.clear()
# print(student)
