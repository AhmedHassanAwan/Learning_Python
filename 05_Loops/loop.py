
# # LOOPS IN PYTHON

# print("loops in python")


# # Loops ka use kisi code ko repeatedly execute karne ke liye hota hai.
#
# Python mein commonly:
# 1. for loop
# 2. while loop
#
# for loop → jab humein kisi sequence/collection ke items par
#            ek ek karke kaam karna ho.
#
# while loop → jab tak koi condition True ho, code repeat hota rahe.


# ============================================================
#   FOR LOOP WITH LIST
# ============================================================

# numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]

# positiveNum = []

# for x in numbers:
#     if x > 0:
#         positiveNum.append(x)
# print(positiveNum)

# # Output:
# # [1, 3, 5, 6, 9, 10]


# # 2. LIST KE HAR ITEM KO PRINT KARNA

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# for x in numbers:
#     print(x)


# # 3. RANGE() — STOP

# for i in range(10):
#     print(i)
# # output:
# # [0,1,2,3,4,5,6,7,8,9] range(10) mein 10 include nahi hota.

# # 4. RANGE(START, STOP)

# for i in range(2, 10):
#     print(i)

# # 2 → start
# # 10 → stop
# # output
# # [2,3,4,5,6,7,8,9]

# # 5. RANGE(START, STOP, STEP)

# for i in range(2, 10, 2):
#     print(i)

# # 2 → start
# # 10 → stop
# # 2 → step


# # Step ka matlab:
# # Har iteration mein kitna increase karna hai.

# # output : [2,4,6,8] # 10 yahan bhi include nahi hota.


# # 7. MULTIPLICATION TABLE

# # num = int(input("Enter any number: "))


# # for x in range(1, 11):
# #     print(f"{num} x {x} = {num * x}")




# . BREAK

#  break key words
# break = "Bas, loop khatam karo."

# number = [1,2,3,4,5,6,7,8,9,0]

# num = 4

# for i in number:
#     if i == num:
#         print(f'{i} found')
#         break
#     else:
#         print(f'{i} not found...')




# . CONTINUE

# continue ka matlab:
# "Current iteration ko skip karo
#  aur next iteration par chale jao."


# for i in range(1, 11):
#     if i == 5:
#         continue
    # print(i)
# output = [1,2,3,4,6,7,8,9,10]




# # pracitce question 
# #  EVEN NUMBERS


# for x in range(1,11):
#      if(x%2 == 0):
#          print(x)


# NUMBER SEARCH

# numbers = [10, 23, 45, 67, 89, 12, 34, 56, 78]
# userinput = int(input("Enter any number: "))

# for x in numbers:

#     if userinput == x:
#         print("Number found")
#         # Number mil gaya,
#         # ab search ki zaroorat nahi.
#         break
# else:
#     print("Number not found")






# ============================================================
#  WHILE LOOP
# ============================================================

# while loop tab tak repeat hota hai jab tak condition True hoti hai.

# basic syntax

# i  = 1
# while i < 10:
#     print(i)
#     i+=1


# reverse loop 

# i = 10

# while i >=1:
#     print(i)
#     i-=1
