class node:
    def __init__(self,name,pri,value):
        self.name = name
        self.pri = pri
        self.data = value
        self.next = None
class Pque:
    def __init__(self):
        self.front = None

    def enqueue(self,nn):
        if self.front == None:
            self.front = nn
            return
        if self.front.pri > nn.pri:
            nn.next = self.front
            self.front = nn
            return
        
        temp = self.front
        while temp.next and temp.next.pri <= nn.pri:
            temp = temp.next
        nn.next = temp.next
        temp.next = nn

    def dequeue(self):
        temp = self.front
        print("deleted element: ", temp.data)
        self.front = self.front.next
        if self.front == None:
            print("Queue is empty now")
            self.rear = None
        temp = None    
             
    def see(self):
        temp = self.front
        while temp:
            print(temp.data, end = "<-")
            temp = temp.next
        print()

q1 = Pque()
q1.enqueue(node("rhi",1,10))
q1.enqueue(node("rhi",2,20))
q1.enqueue(node("rhi",3,30))
q1.enqueue(node("rhi",4,40))
q1.see()
q1.dequeue()