name=input("Enter student name:")
mark=int(input("Enter mark:"))
print("\nstudent:",name)
print("mark:",mark)
if mark>=90:
    print("grade:A")
elif mark>=75:
    print("grade:B")
elif mark>=50:
    print("grade:C")
else:
    print("grade:Fail")
    
