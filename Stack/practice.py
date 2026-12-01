class node :
    def __init__(self,value):
        self.data = value
        self.next = None
class stack :
    def __init__(self):
        self.top = None

    def push(self):
        while True:

            nw = int(input("enter node press 1 to stop"))
            if nw == 1:
                break
            nn = node(nw)
            nn.next = self.top
            self.top = nn

    def push2(self,value):
            nn = node(value)
            nn.next = self.top
            self.top = nn

    def pop(self):
        if self.top is None:
            print("empty")
        temp = self.top 
        self.top = self.top.next
        temp.next = None 

        return temp.data 
    
    def isempty(self):
        return self.top is None

    def display (self):
        temp = self.top 
        while temp :
            print(temp.data)
            temp = temp.next
        print()

    def reverse(self,stack2):
        while not self.isempty():
            value = self.pop()
            stack2.push2(value)
s1 = stack()
s2 = stack()
s1.push()
print("original")
s1.display()
s1.reverse(s2)
print("reversed")
s2.display()

