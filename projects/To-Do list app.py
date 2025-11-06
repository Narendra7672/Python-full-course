# Simple To-Do List App (Console Version)

# List to store the tasks and their status (1)
todo_list = []

#function to add a new task  (3)

def add_task():
    task = input("enter a task:")
    todo_list.append({"Task": task , "Status":"pending"})
    print("New Task Added Successfully!")

# function to view all tasks (4)
def view_task():
    print("Your todo list:")
    if len(todo_list) == 0:
        print("No Pending Tasks!")
    else:
        for index,task in enumerate (todo_list , 1):
            print(f"{index}:{task['Task']} - {task['Status']}")
            print("\n")  

# function to remove a task (5)

def remove_task():
    if len(todo_list) == 0:
        print("List Is Empty!")
    else:
        try:
            search_index = int(input("Enter The task number that you want to remove:")) - 1
            if 0 <= search_index < len(todo_list):
                 remove_task = todo_list.pop(search_index)
                 print(f"Task Remove: {remove_task}")
            else:
                 print("Invalid Task Number.") 
        except ValueError:
            print("Please Enter a Valid Task Number.")     

# function to mark a task as done (6)
def mark_done():
     if len(todo_list) == 0:
        print("List Is Empty!")
     else:
        try:
            search_index = int(input("Enter The task number that you want to mark as complete:")) - 1
            if 0 <= search_index < len(todo_list):
                 todo_list[search_index] ['Status'] = 'Done'
                 print(f"Task{todo_list[search_index]['Task'] } has been marked as done.")
            else:
                 print("Invalid Task Number.") 
        except ValueError:
            print("Please Enter a Valid Task Number.")     

# function to display a menu (2)
def menu():
    while (True):
        print("*** MAIN MENU ***")
        print("1. Add a New Task")
        print("2. View All Tasks")
        print("3. Remove A Task")
        print("4. Mark a Task as completed")
        print("5. Exit")
        choice = input("Enter Your Choice:")
        if choice == "1":
            add_task()
        elif choice == "2":
            view_task()
        elif choice == "3":
            remove_task()
        elif choice == "4":
            mark_done()
        elif choice == "5":
            print("Exiting the application...")
            exit()
        else:
            print("invalid choice! try again!!!")
menu()    


