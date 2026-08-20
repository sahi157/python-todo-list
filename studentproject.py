name = "Student Management System"
print(name)
dic = {
    1:"Add Student",
    2:"View Students",
    3:"Delete Student",
    4:"Exit"
}
print(dict)
stu = []
while(True):
        ch = int(input("Enter your choice: "))
        if ch == 1:
            print("1.Add Student")
            name =input("Enter the Student Name: ")
            roll =input("Enter the Roll Number: ")
            marks =input("Enter the Marks: ")
            stu.append([name,roll,marks])
            print("Student Added Successfully")
        elif ch == 2:
            print("2.View Students  ")
            for s in stu:
                print(s)
        elif ch == 3:
            print("3.Delete Student: ")
            delete = input("Enter the Student Name to delete: ")
            for s in stu:
                if s[0] == delete:
                    stu.remove(s)
                print("Student deleted successfully")
                break
            else:
             print("Student not found")
        elif ch == 4:
            print("4.Exit")
            break