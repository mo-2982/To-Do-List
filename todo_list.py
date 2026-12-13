from task import Task
class ToDoList:
    def __init__(self):
        self.tasks = []
    def add(self,task):
        self.tasks.append(task)
    def remove(self, number):
        if number < 1 or number > len(self.tasks):
            raise ValueError("Invalid number")
        self.tasks.pop(number - 1)
            
    def show(self):
        if len(self.tasks) > 0:
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")
        else:
            print("No tasks yet")
            
    
            
if __name__ == "__main__":
    todo = ToDoList()
    todo.show()
    todo.add(Task("Buy milk", "2 liters", "High"))
    todo.add(Task("Call Ali", "About the project", "Medium"))
    todo.show()
    todo.remove(1)
    todo.show()

    try:
        todo.remove(5)
    except ValueError as e:
        print("Error:", e)
    