# Remember:
# - Smaller priority number = Higher priority.
# - Larger priority number = Lower priority.

class node:
    def __init__(self,val,pri):
        self.data = val
        self.next = None
        self.priority = pri

class Priority:
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self , new):
        if self.front==None:
            self.front = new
            return
        if self.front.priority > new.priority:
            new.next = self.front
            self.front = new
            return
        else:
            temp = self.front

            while temp.next and temp.next.priority <= new.priority: #check next node exists
                temp = temp.next #If the next node has a smaller or equal priority number, we move forward.
        #f the next node has a greater priority number, we stop
            new.next = temp.next
            temp.next = new

    def dequeue(self):
        temp = self.front
        print("deleted element: ", temp.data)
        temp.next = self.front
        temp = None
        
    def display(self):
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()

pq=Priority()
pq.enqueue(node(100,2))
pq.enqueue(node(200,3))
pq.enqueue(node(400,1))
pq.enqueue(node(500,1.5))
pq.display()