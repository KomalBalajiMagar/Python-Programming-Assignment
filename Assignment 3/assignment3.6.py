#6. Write a program to display: #Data type #Memory address
# Size in bytes of a variable entered by the user.


No = input("Enter any value: ")

print("Data Type:", type(No))
print("Memory Address:", id(No))
print("Size in Bytes:", No.__sizeof__())