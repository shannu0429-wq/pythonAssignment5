dict={'Alice':85,'Bob':70,'Charlie':50}
a=str(input("Enter the student's name: "))
s=a in dict
if s==True:
    print(f"{a}'s marks: ",dict[a])
else:
    print("Student not found")
    