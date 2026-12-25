
# 1. BASIC READ

# file = open("demo.txt" , "r")
# print(file)
# close()


# open tag 
# with open("demo.txt", "r") as file:
#     print(file.read())


# 2. WRITE MODE

# with open("student.txt", "w") as file:
#     file.write("Hello World")


# 3. APPEND MODE

# with open("student.txt", "a") as file:
#     file.write("\nI am learning Python")


# 4. CREATE MODE
# Note: Run only if demo2.txt does not exist.


# with open("demo2.txt", "x") as file:
#     file.write("New File Created")


# 5. R+ MODE // write + read

# with open("student.txt", "r+") as file:
#     print(file.read())

#     file.write("\nLearning File Handling")


# 6. W+ MODE // write + read 

# with open("student.txt", "w+") as file:
#     file.write("Hello World")

#     file.seek(0)  # cursro kaha par hay us ko move karna hay 

#     print(file.read())


# # 7. A+ MODE

# with open("student.txt", "a+") as file:
#     file.write("\nNew Python Data")

#     file.seek(0)

#     print(file.read())


# 8. X+ MODE
# # Note: Run only if newfile.txt does not exist.

# with open("newfile.txt", "x+") as file:
#     file.write("Python Data Insert")

#     file.seek(0)

#     print(file.read())


# 9. READ METHOD sab file ko read karna hay 

# with open("student.txt", "r") as file:
#     print(file.read())


# 10. READLINE METHOD har line ko read karna hay hay 

# with open("student.txt", "r") as file:
#     print(file.readline())
#     print(file.readline())


# 11. READLINES METHOD // data ko list may dekhana hay

# with open("student.txt", "r") as file:
#     data = file.readlines()
#     print(data)


# 12. WRITE METHOD

# with open("student.txt", "w") as file:
#     file.write("Hello Python")


# 13. WRITELINES METHOD

# lines = [
#     "Python\n",
#     "File Handling\n",
#     "File Input Output"
# ]

# with open("student.txt", "w") as file:
#     file.writelines(lines)


# 14. TELL METHOD

# with open("student.txt", "r") as file:
#     print(file.tell())

#     file.read(5)

#     print(file.tell())


# 15. SEEK METHOD

# with open("student.txt", "r") as file:
#     file.read(5)

#     file.seek(0)

#     print(file.read())


# Error handling in python 

# try:
#     with open("demo1.txt" , "r") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("file not found ")
# finally:
#     print("work is scucessfully !")




# Binary file 


# Binary Read

# with open(r"C:\Users\LAPTOP STORE\Pictures\osman.jpg", "rb") as file:
#     data = file.read()
#     print(data)


# # Binary Write

# with open(r"C:\Users\LAPTOP STORE\Pictures\osman1.jpg", "wb") as file:
#     file.write(data)


# Image ko copy karne ka asan tarika 
# python may shutil b aik module hay


# import shutil

# shutil.copy(
#     r"C:\Users\LAPTOP STORE\Pictures\osman.jpg",
#     r"C:\Users\LAPTOP STORE\Pictures\osman1.jpg",
# )





######## Modules ##########

# 1-User-defined Modules
# 2-Built-in Modules
# 3-Third-party Modules



# 1-User-defined Modules

# import cal

# res = cal.sum(2,2)
# print(res)




# 1-Built-in Modules


# import os

# os.remove("demo.txt")


# File ya folder ka naam change karta hai.

# import os

# os.rename("demo.txt" , "demo1.txt")



