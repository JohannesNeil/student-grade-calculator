# System Title 
print("====================================")
print("      Student Grade Calculator      ")
print("====================================")
# Data storing in Variables
name = input("Enter Your Name: ")
math = int (input("Enter Your Math Grade: "))
english = int (input("Enter Your English Grade: "))
science = int(input("Enter Your Science Grade: "))
literature = int (input("Enter Your Literature Grade: "))
history = int (input("Enter Your History Grade: "))
# Calculating grade average
grade = math + english + science + literature + history
avg = grade / 5
#Output
print(f"Name: {name}")
print(" ")
print("Subjects:")
print(" ")
print(f"Math............... {math} ")
print(f"English............... {english} ")
print(f"Science............... {science} ")
print(f"Literature............... {literature} ")
print(f"History............... {history} ")
print("====================================")
# Remarks
print(" ")
print(f"General Average: {avg}")
print(" ")
if avg >= 75:
    print("Status: Passed")
else:
    print("Status: Failed")