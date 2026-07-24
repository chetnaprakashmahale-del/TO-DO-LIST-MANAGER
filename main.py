import json
import os

FILE_NAME = "tasks.json"


# -----------------------------
# File Functions
# -----------------------------
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            return []
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# -----------------------------
# Logic Functions
# -----------------------------
def add_task(tasks):
    title = input("Enter Task: ")

    task = {
        "title": title,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("\nTask Added Successfully!\n")


def view_tasks(tasks):
    if not tasks:
        print("\nNo Tasks Available.\n")
        return

    print("\n------ TO-DO LIST ------")

    for index, task in enumerate(tasks, start=1):

        status = "Done" if task["done"] else "Pending"

        print(f"{index}. {task['title']} [{status}]")

    print()


def delete_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        num = int(input("Enter Task Number to Delete: "))

        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"\n'{removed['title']}' Deleted Successfully.\n")
        else:
            print("Invalid Task Number.")

    except ValueError:
        print("Please Enter a Valid Number.")


def mark_done(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        num = int(input("Enter Task Number Completed: "))

        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            save_tasks(tasks)
            print("\nTask Marked as Completed.\n")
        else:
            print("Invalid Task Number.")

    except ValueError:
        print("Please Enter a Valid Number.")


# -----------------------------
# Main Program
# -----------------------------
def main():

    tasks = load_tasks()

    while True:

        print("===== TO-DO LIST MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            delete_task(tasks)

        elif choice == "4":
            mark_done(tasks)

        elif choice == "5":
            print("\nThank You!\n")
            break

        else:
            print("Invalid Choice.\n")


if __name__ == "__main__":
    main()