name = "---TO DO LIST---"
print(name)
list = ["1. Add Task", 
        "2. View Task", 
        "3. Delete Task",
         "4. Exit"]
print(list)
Task = []
while(True):
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print("1.Add Task")
            Task.append(input("Enter the Task: "))
        elif choice == 2:
            print("2.View Task")
            for t in Task:
                print(t)
        elif choice == 3:
            print("3.Delete Task")
            delete = input("Enter the task to delete: ")

            if delete in Task:
                Task.remove(delete)
                print("Task deleted successfully")
        elif choice == 4:
            print("4.Exit")
            break 
      
