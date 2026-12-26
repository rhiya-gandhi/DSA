class node:
    def __init__(self,value):
        self.data = value
        self.left = None
        self.right = None
class BST:
    def __init__(self):
        self.root = None
        self.leafcnt = 0
        self.nonleafcnt = 0 
        self.cnt = 0 
    def insert(self,nn):
        if self.root == None:
            self.root = nn
        else:
            temp = self.root
            while True:
                if nn.data < temp.data:
                    if temp.left is None:
                        temp.left = nn
                        return 
                    else:
                        temp = temp.left

                elif nn.data >= temp.data:
                    if temp.right is None:
                        temp.right = nn
                        return
                    else:
                        temp = temp.right 

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.cnt += 1
            if rt.left is None and rt.right is None:
                self.leafcnt += 1 
            if rt.left is not None or rt.right is not None:
                self.nonleafcnt += 1
            self.inorder(rt.right)

    def count(self,rt):
        self.leafcnt = 0
        self.nonleafcnt = 0 
        self.cnt = 0 
        self.inorder(rt)

    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data, end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end=" ")

    def del_node(self,rt, value): #root is current node , val is to be deleted 
        if rt is None: # tree is empty
            return rt
        
        if value < rt.data:
            rt.left = self.del_node(rt.left, value) #Search left here we call the method again to start the process (so we pass rt.left the current value and the value to be deleted )
        elif value > rt.data:
            rt.right = self.del_node(rt.right, value) #Search right (we assign the recursive call back to the previous part because after reveiving none that is connected to the previopus node )

        else: #if neither of the above is true then we have found the node so now search for his kids
        #No left child
            if rt.left is None:
                return rt.right
        #No right child
            elif rt.right is None:
                return rt.left
        # Two children
            temp = rt.right #find succesor= right once left until the end 
            while temp.left:
                temp = temp.left
            rt.data = temp.data #replace data rt.data is the node that we want to delete so succesor node copied into deletion node
            rt.right = self.del_node(rt.right, temp.data) #delete successor from right tree
        return rt

    def minmax(self):
        temp = self.root
        while temp.left:
            temp = temp.left
        print("\n min",temp.data)
        temp = self.root
        while temp.right:
            temp = temp.right
        print("max", temp.data)

b1 = BST ()
b1.insert(node(10))
b1.insert(node(50))
b1.insert(node(9))
b1.insert(node(6))
b1.insert(node(40))
b1.inorder(b1.root)
b1.root= b1.del_node(b1.root,40)
print("\n tree with deleted node")
b1.inorder(b1.root)
b1.minmax()
b1.count(b1.root)
print("leafn", b1.leafcnt)
print("nonleaf", b1.nonleafcnt)
print("all cnt", b1.cnt)




