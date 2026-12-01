class node:
    def __init__(self, value):
        self.data = value
        self.next = None    
class LQueue:
    def __init__(self):
        self.front=self.rear=None
    def enqueue(self):
        while True:
            nw = int(input("enter the node press 1 to stop: "))
            nn = node(nw)
            if nw == 1:
                break
            if self.rear:
                self.rear.next = nn
                self.rear = nn
            else:
                self.rear = self.front = nn
    def dequeue(self):
        temp = self.front
        print("deleted node", temp.data)
        self.front = self.front.next
        if self.front == None: #if there is only one node and that also we delete
            print("queue is empty now")
            self.rear = None
        temp= None
    def is_empty(self):
        return self.front is None

    def see (self):
        temp = self.front
        if self.is_empty():
            print("empty queue")
        while temp:
            print(temp.data, end = "->")
            temp = temp.next

que = LQueue()
que.enqueue()
que.see()
que.dequeue()
que.see()
