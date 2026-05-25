import json
import os

class Task:
    def __init__(self, task_id, title, completed=False):
        self.task_id = task_id
        self.title = title
        self.completed = completed

    # convert task object to (dictionary format) for loacl storage
    def to_dict(self):
        return {
            "id": self.task_id,
            "title": self.title,
            "completed": self.completed
        }
    
    # convert dictionary data to task onjects data  
    @staticmethod
    def from_dict(data):
        return Task(
            task_id = data["id"],
            title = data["title"],
            completed = data["completed"]
        )
    
class TodoApp:
    FILE_NAME = "todos.json"

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as file:
                data = json.load(file)
                self.tasks = [Task.from_dict(item) for item in data]
        else:
            self.tasks = []

    def save_tasks(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def add_task(self, title):
        new_id = max([task.task_id for task in self.tasks], default=0) + 1
        task = Task(new_id, title)
        self.tasks.append(task)
        self.save_tasks()
        print("Task added successfully !")

    def view_task(self):
        if not self.tasks:
            print("No tasks found.")
            return 
        
        print("\n ------ Todo List -------\n")
        for task in self.tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"ID: {task.task_id} | {task.title} | {status}")

    def update_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                print("1, Change title")
                print("2, Toggle completion status")
                
                choice = input("Choose option: ")
                
                if choice == "1":
                    new_title = input("Enter new title: ")
                    task.title = new_title
                elif choice == "2":
                    task.completed = not task.completed
                else:
                    print("Invalid choice")
                    return 
                
                self.save_tasks()
                print("Task updated")
                return 
        print("Task not found")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                print("Task deleted!")
                return
        print("Task not found")

def main():
    app = TodoApp()
    
    while True:
        print("\n ---- Todo App ----\n")
        print("1, Add Task")
        print("2, View Todos")
        print("3, Update Task")
        print("4, Delete Task")
        print("5, Exit")

        choice = input("Enter an option: ")
        
        if choice == "1":
            title = input("Enter task title: ")
            app.add_task(title)
        elif choice == "2":
            app.view_task()
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID: "))
                app.update_task(task_id)
            except ValueError:
                print("Please enter a valid ID !")
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID: "))
                app.delete_task(task_id)
            except ValueError:
                print("Please enter a valid ID !")
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
