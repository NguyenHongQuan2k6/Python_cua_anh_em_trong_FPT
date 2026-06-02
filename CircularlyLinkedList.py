class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
class CircularlyLinkedList:
    def __init__(self):
        self.tail=None
    
    def isempty(self):
        return self.tail is None
    
    def insertlast(self,x):
        self.insertfirst(x)
        self.tail=self.tail.next
    
    
    def display(self):
        if self.isempty():
            print("Empty")
            return
        
        current = self.tail.next  
        while True:
            print(current.data, end=" ")
            current = current.next
            if current == self.tail.next: 
                break    
        print()
    def insertfirst(self,x):
        newNode=Node(x)
        if self.isempty():
            self.tail=newNode
            newNode.next=newNode
            return
        newNode.next=self.tail.next
        self.tail.next=newNode
cList=CircularlyLinkedList()
cList.insertfirst(0)
cList.insertfirst(1)
cList.insertfirst(2)
cList.insertlast(3)

cList.display()