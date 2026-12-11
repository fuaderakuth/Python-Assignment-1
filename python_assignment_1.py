# Data Structures - Strings & Tuples
# Strings
# 1. String Concatenation
# string1= "Hello "
# string2= input("Enter your Name: ")
# student= string1 + string2
# print(student)

# string3= ", welcome to Python programming"
# msg = student + string3
# print(msg)

# 2. String Slicing and Indexing

msg1= "Hello Zara, welcome to Python programming"
print(msg1)
print(len(msg1))
# a. Print the first character of the string
print(msg1[0])
# b. Print the last character of the string
print(msg1[-1])
# Print the first 5 characters of the string.
print(msg1[:5])
# Print the last 11 characters of the string.
print(msg1[-11:])
# Print the string in reverse.
print(msg1[::-1])
# Use slicing and print the word “Python” from the existing string
print(msg1[23:29])

# 3. String Methods

strM = "Python beginner tutorial"
print(strM)

# a. Convert the sentence to uppercase
print(strM.upper())
# b. Convert the sentence to lowercase
print(strM.lower())
# c. Use Capitalize and return the sentence to the original input form.
print(strM.capitalize())
# d. Count the total number of occurrences of character ‘t’ in the string.
print(strM.count('t'))
# Replace all occurrences of “Python” with “Machine Learning” in the input string
print(strM.replace("Python", "Machine Learning"))

# 2. Tuples
tuple1 = (10,20,30)
tuple2 = (40,50,60)
# a. Concatenate the two tuples and store it in “t_combine”
t_combine= tuple1 + tuple2
print(t_combine)
# b. Repeat the elements of “t_combine” 3 times
t_repeat = t_combine * 3
print(t_repeat)
# c. Access the 3rd element from “t_combine”
print(t_combine[2])
# d. Access the first three elements from “t_combine”
print(t_combine[:3])
# e. Access the last three elements from “t_combine”
print(t_combine[-3:])