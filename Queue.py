class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
class Queue:
    def __init__(self):
        self.head=None
        self.tail=None
    
    def isempty(self):
        return self.head==None
    
    def enqueue(self,x):
        newNode=Node(x)
        if self.isempty():
            self.head=newNode
            self.tail=newNode
        else:
            self.tail.next=newNode
            self.tail=newNode
    
    def display(self):
        if self.isempty():
            print('Empty')
            return
        current=self.head
        while current is not None:
            print(current.data,end=' ')
            current=current.next
        print()
    def dequeue(self):
        if self.isempty():
            print('Empty')
            return
        val=self.head
        self.head=self.head.next
        if self.head==self.tail:
            self.head=self.tail=None
        return val
    
    def first(self):
        if self.isempty():
            print('Empty')
            return
        return self.head.data
    
q=Queue()
q.enqueue(1)

q.display()
node=q.dequeue()
if node:
    print(node.data)
        