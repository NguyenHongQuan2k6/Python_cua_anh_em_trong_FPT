class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
    
class LinkedListStack:
    def __init__(self):
        self.head=None
        
    def isempty(self):
        return self.head==None
    
    def peek(self):
        return self.head
    
    def push(self,x):
        newNode=Node(x)
        if self.isempty():
            self.head=newNode
        else:
            newNode.next=self.head
            self.head=newNode
    
    def pop(self):
        if self.isempty():
            print('Nothing to remove')
        temp=self.head
        self.head=self.head.next
        return temp
    
    def display(self):
        if self.isempty():
            print('Empty')
            return
        print('Top --> Bottom')
        current=self.head
        while current is not None:
            print(current.data,end=' ')
            current=current.next
        print()
        
lStack=LinkedListStack()
lStack.push(2)
lStack.push(7)
lStack.push(3)
lStack.push(5)
lStack.push(6)
lStack.display()

'''
node=lStack.pop()
if node:
    print(node.data)'''

node=lStack.peek()
if node:
    print(node.data)