class node:
    def __init__(self,value,id):
        self.data = value
        self.id = id
        self.next = None
class Pqueue:
    def __init__(self):
        self.front= None

    def enqueue(self,new_node):
        if self.front is None or  self.front.id> new_node.id:
            new_node.next = self.front
            self.front = new_node
            return
        temp = self.front
        if temp.next and temp.next.id < new_node.id:
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node

    def dequeue(self):
        temp = self.front
        print("\n deleted node : ", temp.data)
        self.front = self.front.next
        if self.front == None: 
            print("Queue is empty now")
        temp = None
        
    def see(self):
        temp = self.front
        while temp:
            print(temp.data, end=" ")
            temp = temp.next


que = Pqueue()
que.enqueue(node(10,1))
que.enqueue(node(20,3))
que.enqueue(node(30,4))
que.enqueue(node(40,2))
que.see()
que.dequeue()
que.see()
            
