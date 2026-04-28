import random
global task_id
task_id = 0

class Queue:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def enqueue(self, item):
        self.items.insert(0,item)

    def dequeue(self):
        return self.items.pop()

    def size(self):
        return len(self.items)
        
        
class Task:
    def __init__(self, timestamp):
        self.timestamp = timestamp
        self.operations = random.randrange(1000000,500000000)

    def getStamp(self):
        return self.timestamp

    def get_operations(self):
        return self.operations

    def waitTime(self, current_time):
        return current_time - self.timestamp
        
class Server:
    def __init__(self, ops):
        self.ops = ops
        self.current_task = None
        self.time_remaining = 0

    def tick(self):
        if self.current_task != None:
            self.time_remaining = self.time_remaining - 1
            if self.time_remaining <= 0:
                self.current_task = None

    def busy(self):
        return self.current_task is not None

    def startNext(self,new_task):
        self.current_task = new_task
        self.time_remaining = new_task.operations/self.ops

def new_computation_task():
    num = random.randrange(1,37)
    return num == 36
    
SimulationTime = int(input("Enter Time:"))
ops = int(input("Enter number of operations per second:"))
Cost = int(input("How much you want to put:"))

def simulation(SimulationTime, ops):

    server = Server(ops)
    serverQueue = Queue()
    waitingtimes = []
    totalCost = 0 
    global task_id

    for currentSecond in range(SimulationTime):

      if new_computation_task():
         task = Task(currentSecond)
         serverQueue.enqueue(task)
         totalCost += Cost

      if (not server.busy()) and (not serverQueue.isEmpty()):
        nexttask = serverQueue.dequeue()
        waitingtimes.append(nexttask.waitTime(currentSecond))
        server.startNext(nexttask)
        task_id += 1
      server.tick()

    averageWait=sum(waitingtimes)/len(waitingtimes)
    print("Average Wait %6.2f secs %3d tasks remaining."%(averageWait,serverQueue.size()))
    print(f"Total Costs: ${totalCost}")
    print(f"Current task: {task_id}")
    
for i in range(3):
    simulation(SimulationTime, ops)