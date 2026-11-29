class node:
    def __init__(self,value):
        self.data = value
        self.next = None
class stack:
    def __init__(self):
        self.top = None
    def isempty(self):
        return self.top is None
    
    def push(self):
        while True:
            nw = int(input("enter the value of node | press 1 to stop: "))
            if nw == 1:
                break
            nn = node(nw)
            nn.next = self.top #connects new node to the old top 
            self.top = nn #makes new node the top
    def pop(self):
        if self.isempty():
            print("stack is empty ")
        else:
            temp = self.top
            print("poped element" , temp.data) #top most element
            self.top = self.top.next #top becomes the top next element
            temp = None #removing temporary reference to fully delete 
            
    def see(self):
        if self.isempty():
            print("Stack is empty")
        else:
            print("stack contains: ")
            temp = self.top
            while temp:
                print(temp.data)
                temp = temp.next
st = stack()
st.push()
st.see()
st.pop()
st.see()