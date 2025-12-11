# todo_list.py

class Task:
    def __init__(self, title, description="", priority="medium"):
        self.title = title
        self.description = description
        self.priority = priority
        self.completed = False

    def mark_completed(self):
        self.completed = True

class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, description="", priority="medium"):
        task = Task(title, description, priority)
        self.tasks.append(task)

    def list_tasks(self):
        return self.tasks

    def clear_tasks(self):
        self.tasks = []

    def mark_completed(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_completed()
                return True
        return False


if __name__ == "__main__":
    todo = ToDoList()
    print("To-Do List Manager running...")
