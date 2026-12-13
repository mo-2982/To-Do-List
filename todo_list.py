from task import Task
class ToDoList:
    def __init__(self):
        self.tasks = []
    def add(self,task):
        self.tasks.append(task)
    def show(self):
        if len(self.tasks) > 0:
            for task in self.tasks:
                print(task)
        else:
            print("No tasks yet")
            
if __name__ == "__main__":
    todo = ToDoList()
    todo.show()
    todo.add(Task("Buy milk", "2 liters", "High"))
    todo.add(Task("Call Ali", "About the project", "Medium"))
    todo.show()
    