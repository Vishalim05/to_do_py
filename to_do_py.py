def load_tasks():
    try:
        with open("tasks.txt","r") as file:
            clean_list = []
            for line in file:
                clean_list.append(line.strip())
            return clean_list
    except FileNotFoundError:
        return []
    
def save_tasks(tasks):
    with open("tasks.txt","w") as file:
        for task in tasks:
            file.write(task +"\n") 

def show_tasks(tasks):
    if not tasks:
        print("No task found")
    else:
        for i, task in enumerate(tasks,1):
            print(f"{i}.{task}")

def add_tasks(tasks):
    new_task = input("Enter the task: ")
    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added!")

def delete_task(index, tasks):
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
        print("Task deleted successfully.")
    else:
        print("Invalid task number.")


def main():
    tasks = load_tasks()
    while True:
        print("\n1. Show Tasks\n2. Add Task\n 3.Delete Task\n4.Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice =="2":
            add_tasks(tasks)
        elif choice == "3":
           show_tasks(tasks)
           index = int(input("Enter task number to delete: ")) - 1
           delete_task(index, tasks)

        elif choice == "4":
            print("Good bye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()