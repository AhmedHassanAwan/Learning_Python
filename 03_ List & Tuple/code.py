# print("class_03")
# print(" List & Tuple")

# JavaScript → Array
# Python → List

# city_01 = "karachi"
# city_02 = "Lahore"
# city_03 = "islamabad"

# print(city_01 , city_02 , city_03)


# List

# cities = ["karachi", "Lahore", "islamabad"] 
# print(cities[0])
# print(cities[1])
# print(cities[2])



#  Python ki list mein different data types ek hi list ke andar rakh sakte ho.

# students = ["Ahmed", 19, 5.5, True]

# # "Ahmed" → String
# # 19       → Integer
# # 5.5      → Float
# # True     → Boolean

# print(students[0])
# print(students[3])

# print("Welcome To", students[0])


# 1. Existing element change karna

# cities = ["Karachi", "Lahore", "Islamabad"]

# print(cities) # "Karachi", "Lahore", "Islamabad" 

# cities[0] = "Multan"

# print(cities) # "Multan", "Lahore", "Islamabad"



# 2. List ke end mein item add karna — append()
# APPEND() → END MEIN VALUE ADD KARNA

# cities = ["karachi" , "Lahore"]
# print(cities)

# cities.append("Multan")
# print(cities)

# Result:
# ["Karachi", "Lahore", "Multan"]

# append() → hamesha list ke END mein value add karta hai.


# 3. Beech mein item add karna — insert()
# INSERT() → SPECIFIC INDEX PAR VALUE ADD KARNA

# cities = ["karachi" , "Lahore"]
# print(cities)

# cities.insert(0 , "Multan")
# print(cities)

# Result:
# ["Multan", "Karachi", "Lahore"]

# insert(index, value)
# insert() → kisi specific index par value add karta hai.
# Baaki elements right side shift ho jate hain.




# Lists: Taking slices out of them ( LIST SLICING)

# cities = ["Karachi", "Lahore", "Islamabad", "Multan", "Quetta"]
# indexes   0       ,  1     ,      2      ,    3   ,    4

# print(cities[1:4])
# Result:
# ["Lahore", "Islamabad", "Multan"]

# IMPORTANT:
# Start index INCLUDE hota hai.
# End index INCLUDE NAHI hota.

# [start:end]


# print(cities[:4])

# Start na dene par Python beginning se start karta hai.


# print(cities[1:])

# End na dene par Python end tak jata hai.



# print(cities[1:-1])
# print(cities[:4]) agr strt ki value na do yya bydefault start say hii la kar day ga


# DEL → INDEX SE ELEMENT DELETE KARNA


# cities = ["Karachi", "Lahore", "Islamabad", "Multan", "Quetta"]

# del cities[0]

# print(cities)

# Index 0 wali value "Karachi" delete ho gayi.


# Multiple consecutive elements delete karne ke liye slicing:

# cities = ["Karachi", "Lahore", "Islamabad", "Multan", "Quetta"]

# del cities[0:3]

# print(cities)

# Result:
# ["Multan", "Quetta"]


# IMPORTANT:
# del → INDEX/position ke through delete karta hai.


# REMOVE() → VALUE SE ELEMENT DELETE KARNA


# cities = ["Karachi", "Lahore", "Islamabad", "Multan", "Quetta"]

# cities.remove("Karachi")

# print(cities)

# "Karachi" value ko search karke delete karega.


# IMPORTANT:
# remove() → VALUE ke through delete karta hai.




# List Methods

# number = [1, 4, 6, 7, 8, 5, 3]


# append() → List ke END mein value add karta hai
# Example:
# number.append(30)


# insert() → Kisi specific INDEX par value add karta hai
# Example:
# number.insert(2, 30)


# sort() → Chhote se bade order mein sort karta hai
# Example:
# number.sort()


# sort(reverse=True) → Bade se chhote order mein sort karta hai
# Example:
# number.sort(reverse=True)


# reverse() → List ka order ULTA kar deta hai
# Example:
# number.reverse()


# print(number)




# # pop() — last element remove  Index se remove
# number = [1, 4, 6, 7, 8, 5, 3]

# # number.pop()
# number.pop(2)

# print(number) # [1, 4, 6, 7, 8, 5]
# print(number) #[1, 4, 7, 8, 5, 3]

# ################


# append()  → End mein add
# insert()  → Specific index par add
# remove()  → Value se remove
# pop()     → Index se remove (default = last)




# number = [1,2,3,4,5]
# # number.append(10)
# # number.insert(1,20)
# # number.pop(1)
# # number.remove(4)
# del number[2]
# print(number)





# ###  Tuple in python # ###

# 1. Tuple kya hota hai?

# Tuple bhi List ki tarah multiple values ko ek variable mein store karta hai.

# list 
# cities = ["Karachi", "Lahore", "Islamabad"]

# Tuple
# cities = ("Karachi", "Lahore", "Islamabad")

####     Difference #### 

# Difference sirf brackets ka nahi hai — main difference ye hai ke Tuple ko create karne ke baad uski values change nahi kar sakte. List = Changeable ✅  ||  Tuple = Not Changeable ❌ or index b 0 say start hoty hay 
# 3. Tuple mein different data types bhi rakh sakte ho


# student = ("Ahmed", 19, 5.5, True)

# print(student)

# Bilkul List ki tarah:

# "Ahmed" → string
# 19 → integer
# 5.5 → float
# True → boolean


# my_trouple = ("karachi" , "lahore")
# print(my_trouple)
# print(type(my_trouple))


# touple = ("ali" , 101 , True)
# print(touple)
# print(touple[0])
# print(touple[1])
# print(touple[2])

# touple[0] = "ahmed"
# print(touple)


# Tuple  Method
 
tup = (1,2,3, 2 ,4 , 2 , 44 , 6 , 7 , 7, 5,4 , 2 )
# print(tup.index(4))  # yaha indx pata kar rhy hay kay   is value ka kai index hy 
# print(tup.count(2))   ya ha par count hoo rh hay  kayya words kitny bar ay e.g 2 4 bar hay 


#practice question 
# 1 palindorome


# str = ["m" , "a" , "m"]

# copy_str = str.copy()

# copy_str.reverse()

# print(str)
# print(copy_str)




# if(str == copy_str):
#     print("Its is a Palindrome")
# else: 
#     print("Not palindrome")










# # ============================================================
# # Python List Practice
# # ============================================================

# fruit = ["apple", "mango", "banana"]

# print(fruit)

# # 1. append() → END mein add karta hai

# fruit.append("orange")

# # Result:
# # ["apple", "mango", "banana", "orange"]


# # ------------------------------------------------------------

# # 2. pop() → END se remove karta hai

# fruit.pop()

# # Result:
# # ["apple", "mango", "banana"]


# # ------------------------------------------------------------

# # 3. insert() → kisi bhi INDEX par add karta hai


# # insert(index, value)

# fruit.insert(0, "orange")     # index 0 = start/front

# # Result:
# # ["orange", "apple", "mango", "banana"]


# fruit.insert(2, "grapes")     # index 2 par add

# # Result:
# # ["orange", "apple", "grapes", "mango", "banana"]


# # ------------------------------------------------------------

# # 4. remove() → VALUE ko remove karta hai
# # Ismein INDEX nahi, VALUE deni hoti hai

# fruit.remove("grapes")

# # Result:
# # ["orange", "apple", "mango", "banana"]


# # ------------------------------------------------------------

# # 5. del → INDEX se remove karta hai
# # Ismein INDEX NUMBER dena hota hai

# del fruit[0]

# # index 0 wala item remove ho jayega


# # Multiple items bhi delete kar sakte ho:
# # del fruit[1:3]


# # ------------------------------------------------------------

# # 6. clear() → POORI LIST ko empty karta hai

# fruit.clear()

# print(fruit)

# # Output:
# # []

# ============================================================
# ⭐ LIST SLICING
# ============================================================
# Slicing ka matlab:
# List mein se kuch values ka "piece" nikalna.
#
# Syntax:
# list[start:end]
#
# IMPORTANT:
# start → include hota hai ✅
# end   → include NAHI hota ❌
# ============================================================


cities = [
    "Atlanta",
    "Baltimore",
    "Chicago",
    "Denver",
    "Los Angeles",
    "Seattle"
]

print(cities)


# ============================================================
# 1. [:4] → START se index 4 se pehle tak
# ============================================================

result = cities[:4]

print(result)

# Index:
#   0          1           2         3          4          5
#   ↓          ↓           ↓         ↓          ↓          ↓
# Atlanta   Baltimore   Chicago   Denver   Los Angeles  Seattle
#   ✅          ✅          ✅        ✅          ❌
#
# [:4] ka matlab:
# "START se chalo aur index 4 par STOP karo"
#
# Output:
# ['Atlanta', 'Baltimore', 'Chicago', 'Denver']


# ============================================================
# 2. [2:] → index 2 se START karo aur END tak jao
# ============================================================

result = cities[2:]

print(result)

# Index:
#   0          1           2         3          4          5
#   ↓          ↓           ↓         ↓          ↓          ↓
# Atlanta   Baltimore   Chicago   Denver   Los Angeles  Seattle
#                         ✅         ✅          ✅          ✅
#
# [2:] ka matlab:
# "Index 2 se start karo aur END tak jao"
#
# Output:
# ['Chicago', 'Denver', 'Los Angeles', 'Seattle']


# ============================================================
# 🧠 SLICING KA SHORTCUT
# ============================================================

# [:4]
# ↑
# Start nahi diya → START se shuru


# [2:]
#   ↑
# End nahi diya → END tak jao


# [1:4]
#   ↑ ↑
# start end
#
# Index 1 se start
# Index 4 se pehle stop


# ============================================================
# ⭐ BAS YE YAAD RAKHO
# ============================================================

# [:4]    → START se 4 se pehle tak
# [2:]    → 2 se END tak
# [1:4]   → 1 se 4 se pehle tak
# [:]     → POORI LIST
