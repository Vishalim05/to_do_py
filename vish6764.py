class TaskManager:
    def __init__(self, filename="tasks.txt"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        try:
            with open(self.filename, "r") as file:
                return [line.strip() for line in file.readlines()]
        except FileNotFoundError:
            return []

    def save_tasks(self):
        with open(self.filename, "w") as file:
            for task in self.tasks:
                file.write(task + "\n")

    def show_tasks(self):
        if not self.tasks:
            print("\nNo tasks found.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(self.tasks, 1):
                print(f"{i}. {task}")

    def add_task(self, task_desc):
        task = f"[ ] {task_desc}"
        self.tasks.append(task)
        self.save_tasks()
        print("Task added successfully.")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            self.save_tasks()
            print(f"🗑️ Deleted: {removed}")
        else:
            print(" Invalid task number.")

    def mark_completed(self, index):
        if 0 <= index < len(self.tasks):
            if self.tasks[index].startswith("[x]"):
                print("⚠️ Task already completed.")
            else:
                task_desc = self.tasks[index][4:]
                self.tasks[index] = f"[x] {task_desc}"
                self.save_tasks()
                print(" Task marked as completed.")
        else:
            print(" Invalid task number.")

    def run(self):
        while True:
            print("\n--- To-Do List Manager ---")
            print("1. Show Tasks")
            print("2. Add Task")
            print("3. Delete Task")
            print("4. Mark Task as Completed")
            print("5. Exit")

            choice = input("Choose an option (1-5): ")

            if choice == "1":
                self.show_tasks()

            elif choice == "2":
                task = input("Enter the task: ")
                self.add_task(task)

            elif choice == "3":
                self.show_tasks()
                try:
                    index = int(input("Enter task number to delete: ")) - 1
                    self.delete_task(index)
                except ValueError:
                    print(" Please enter a valid number.")

            elif choice == "4":
                self.show_tasks()
                try:
                    index = int(input("Enter task number to mark completed: ")) - 1
                    self.mark_completed(index)
                except ValueError:
                    print(" Please enter a valid number.")

            elif choice == "5":
                print(" Exiting Task Manager. Goodbye!")
                break

            else:
                print(" Invalid choice. Try again.")


if __name__ == "__main__":
    manager = TaskManager()
    manager.run()