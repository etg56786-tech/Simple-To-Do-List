# Simple TO DO List#
import json
from datetime import datetime, date
import sys
tasks = []

def saveTasks():
    try:
        with open("tasks.json", "w") as saveFiles:
            json.dump(tasks, saveFiles, default=str)
    except FileNotFoundError:
            print("error in saving tasks")
def loadTasks():
    global tasks
    try:
        with open("tasks.json", "r") as saveFiles:
            tasks = json.load(saveFiles)
            for task in tasks:
                task["Due Date"] = datetime.strptime(task["Due Date"], "%Y-%m-%d").date()
    except FileNotFoundError:
            tasks = []
def viewTasks():
    if len(tasks) == 0:
        print("No tasks to view")
    else:
        for i in range(len(tasks)):
            task = tasks[i]
            if tasks[i]["completed"] == False:
                status = "[_]"
            else:
                status = "[X]"
            overdue = ""
            if tasks[i]["Due Date"] < date.today() and not tasks[i]["completed"]:
                overdue = "⚠️ OVERDUE!"
            print(f"{i + 1}, {status}, {task['title']} (Due: {task['Due Date']}){overdue}\n")

def addTask(): #allow for more customization options due date, priority
    title = input("What task would you like to add?: ").strip()
    completed = False
    dueDate = input("When is the Due Date? Please enter in YYYY-MM-DD: ").strip()
    try:
        due_date = datetime.strptime(dueDate, "%Y-%m-%d").date()
        if due_date < date.today():
            print("Please enter a day in the future.\n")
            return
    except ValueError:
        print("Invalid date format! Please use YYYY-MM-DD format.")
        return

    task = {'title': title, 'completed': completed, "Due Date": due_date}
    tasks.append(task)
    print("Added!\n")

def removeTask():
    for i in range(len(tasks)):
        task = tasks[i]
        if not tasks[i]["completed"]:
            status = "[_]"
        else:
            status = "[X]"
        print(f"{i + 1}, {status}, {task['title']} (Due: {task['Due Date']})\n")
    if len(tasks) == 0:
        print("No tasks to remove")
    else:
        itemRemoved = int(input("Please input the specific task you want removed by number. "))
        try:
            del (tasks[itemRemoved - 1])
            print("Completed!\n")
        except IndexError:
            print("Not a valid task number.\n")
        except KeyError:
            print("Not a valid task number.\n")
def searchTask():
    if len(tasks) == 0:
        print("No tasks to search for.")
    else:
        searchTask = input("Enter the task you would like to search for: ")
        found = False
        for i in range(len(tasks)):
            if searchTask.lower() in tasks[i]["title"].lower():
                print(f"{i + 1}, {tasks[i]}\n")
                found = True
        if not found:
            print("No task of the sort found\n")
def markTaskComplete():
    run = True
    while run == True: #change this
        for i in range(len(tasks)):
            task = tasks[i]
            if tasks[i]["completed"] == False:
                status = "[_]"
            else:
                status = "[X]"
            print(f"{i + 1}, {status}, {task['title']} (Due: {task['Due Date']})\n")
        if len(tasks) == 0:
            print("No tasks to mark complete")
            break
        else:
            itemChecked = int(input("Please input the specific task you want marked complete. "))
            try:
                markComplete = tasks[itemChecked - 1]
                markComplete["completed"] = True
                print(f"{markComplete} has been marked!\n")
                run = False
            except IndexError:
                print("Not a valid task number.\n")

def editTask(): #allow the user to edit due date and allat
    for i in range(len(tasks)):
        task = tasks[i]
        if not tasks[i]["completed"]:
            status = "[_]"
        else:
            status = "[X]"
        print(f"{i + 1}, {status}, {task['title']} (Due: {task['Due Date']})\n")
    if len(tasks) == 0:
        print("No tasks to edit.")
        return
    else:
        itemEdited = int(input("Please input the specific task you want edited by number. "))
        toEdit = tasks[itemEdited - 1]
        edited = input("What would you like to edit?: *choose between title and due date.* ").strip().lower()
        if edited == "title":
            toEdit["title"] = input("What would you like to edit the title to? ").strip()
            print("Edited!\n")
        elif edited == "due date":
            
            dueDate = input("When is the Due Date? Please enter in YYYY-MM-DD: ").strip()
            try:
                due_date: date = datetime.strptime(dueDate, "%Y-%m-%d").date()
                if due_date < date.today():
                    print("Please enter a day in the future.\n")
                    return
                else:
                    toEdit["Due Date"] = due_date
            except ValueError:
                print("Invalid date format! Please use YYYY-MM-DD format.")
                return
        else:
            print("Invalid input!")
            return

running = True

def main_menu():
    print("1. View all Tasks")
    print("2. Add a Task")
    print("3. Remove a Task")
    print("4. Search Task")
    print("5. Mark Task Complete")
    print("6. Edit Task")
    print("7. Exit")

loadTasks()

while running == True:
    main_menu()
    action = input("What would you like? Please choose from 1-7. ")

    if action == "1":
        viewTasks()

    elif action == "2":
        addTask()

    elif action == "3":
        removeTask()

    elif action == "4":
        searchTask()

    elif action == "5":
        markTaskComplete()

    elif action == "6":
        editTask()
        
    elif action == "7":
        saveTasks()
        print("Saved!")
        print("Exiting..")
        running = False
    else:
        print("That is NOT a valid action!\n")

print("Thank you for using the To-Do List.")
print("Created by Ethan Chen")
