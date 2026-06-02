class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
class Priority:
    def __init__(self):
        self.head=None
        self.tail=None
    
    def enqueue(self,x):
        newNode=Node(x)
        if self.isempty():
            self.head=self.tail=newNode
            return
        if x<=self.head.data:
            newNode.next=self.head
            self.head=newNode
            return
        current=self.head
        while current.next is not None and current.next.data < x:
            current=current.next
        newNode.next=current.next
        current.next=newNode
        if current==self.tail:
            self.tail=newNode
        
    def isempty(self):
        return self.head==None
    
    def dequeue(self):
        if self.isempty():
            print('Empty')
            return
        val=self.head
        self.head=self.head.next
        if self.head is None:
            self.tail=None
        return val
    
    def display(self):
        if self.isempty():
            print('Empty')
            return
        current=self.head
        while current is not None:
            print(current.data,end=' ')
            current=current.next
        print()
        
#QP=Priority()

#QP.enqueue(2)
#QP.enqueue(3)
#QP.enqueue(4)
#QP.enqueue(1)
#QP.enqueue(5)
#QP.display()