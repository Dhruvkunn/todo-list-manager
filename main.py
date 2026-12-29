# To-DO LIST
import json
from pathlib import Path

file_name = Path(__file__).with_name("todo_list.json")



def load_task():
    try:
        with file_name.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"tasks": []}
    except json.JSONDecodeError:
        print("Warning: todo_list.json contains invalid JSON. Starting with an empty task list.")
        return {"tasks": []}
        

def save_task(tasks):
    try:
        with file_name.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2)
    except OSError as error:
        print(f"Failed to save tasks: {error}")

    
def view_task(tasks):
    task_list = tasks["tasks"]
    if len(task_list) == 0:
        print("No tasks to display.")
    else: 
        print("your to-do list: ")
        for idx, task in enumerate(task_list):
            status = "[completed]" if task["complete"] else "[Pending]"  
            print(f"{idx + 1}. {task['description']} {status}") 


def create_task(tasks):
    description = input("Enter the task description: ").strip()
    if description:
        tasks["tasks"].append({"description" : description, "complete" : False})
        save_task(tasks)
        print("task added.")
    else:
        print("Description cannot be empty")    



def mark_task_complete(tasks):
    view_task(tasks)
    try:
        task_number = int(input("Enter the task number to mark as complete: ").strip())
        task_list = tasks["tasks"]
        if 1 <= task_number <= len(task_list):
            tasks["tasks"][task_number - 1]["complete"] = True
            save_task(tasks)
            print("Task marked as complete.")
        else:
            print("Invalid number") 
    except ValueError:
        print("Enter a valid number.")


def main():
    tasks = load_task()

    while True:
        print("\n To-Do List Manager")
        print("1. view tasks")
        print("2. add tasks")
        print("3. complete tasks")
        print("4. exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_task(tasks)
        elif choice == "2":
            create_task(tasks)
        elif choice == "3":
            mark_task_complete(tasks)
        elif choice == "4":
            print("Goodbye")
            break
        else: 
            print("Invalid")


if __name__ == "__main__":
    main()
