# creating an que using list 
class Queue:
    # initializing the queue with empty list
    def __init__(self):
        self.queue = []
    # method to add elements
    def enqueue(self,value):
        self.queue.append(value)
        return self.queue
    # method to remove elements FIFO rule
    def dequeue(self):
        if len(self.queue)==0:
            return "Queue is empty"
        else:
            return self.queue.pop(0)