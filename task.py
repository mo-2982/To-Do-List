class Task:
    def __init__(self,name,description, priority):
        self.name = name
        self.description = description
        self.priority = priority
        
    def __str__(self):
        return(f"[{self.priority}] {self.name} - {self.description}")
    
    

if __name__ == "__main__":
    t = Task("Buy milk", "2 liters", "High")
    print(t.name)
    print(t.description)
    print(t.priority)
    print(t)
        