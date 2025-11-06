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
    # method to check fist element
    def peek(self):
        if len(self.queue)==0:
            return "Queue is empty"
        else:
            return self.queue[0]
    # method to check queue is empty or not
    def isEmpty(self):
        if len(self.queue)==0:
            return True
        else:
            return False
    # method to find size
    def size(self):
        return len(self.queue)


# Creating a queue 
my_queue = Queue()

# adding values
my_queue.enqueue(5)
my_queue.enqueue(4.5)
my_queue.enqueue(5.7)
my_queue.enqueue(55)
my_queue.enqueue("hello")

print("Queue is :",my_queue.queue)

# checking size
print("Size of Queue is:",my_queue.size())

# checking dequeue method 
print(my_queue.dequeue())
print(my_queue.queue)

# checking peek method after dequeue 
print(my_queue.peek())
print(my_queue.queue)

# checking if queue is empty or not
print(my_queue.isEmpty())
