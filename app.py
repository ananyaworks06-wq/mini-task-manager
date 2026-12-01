class TaskManager:

    def __init__(self):
        self.tasks=[]  #creates storage


    def add_task(self,task):
        self.tasks.append(task) #adds data to storage
        return "Task added successfully"

    def get_tasks(self):
        return self.tasks #retrives storage