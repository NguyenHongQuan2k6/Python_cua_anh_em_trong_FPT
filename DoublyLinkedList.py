class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
        self.prev=None
class DoublyLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
    def isempty(self):
        return self.head == None
    
    def insertlast(self,x):
        newNode=Node(x)
        if self.isempty():
            self.head=self.tail=newNode
        else:
            self.tail.next=newNode
            newNode.prev=self.tail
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
        current=self.tail
        while current is not None:
            print(current.data,end=' ')
            current=current.prev
        print()
        
    def insertfirst(self,x):
        newNode=Node(x)
        if self.isempty():
            self.head=newNode
            self.tail=newNode
        else:
            newNode.next=self.head
            self.head.prev=newNode
            self.head=newNode
    def removelast(self):
        if self.isempty():
            print('Empty')
            return
        if self.head==self.tail:
            self.head=self.tail=None
        else:
            self.tail=self.tail.prev
            self.tail.next=None
    
    def removefirst(self):
        if self.isempty():
            print('Empty')
            return
        if self.head==self.tail:
            self.head=self.tail=None
        else:
            self.head=self.head.next
            self.head.prev=None
            
    def insertafter(self,d,x):
        newNode=Node(x)
        if self.isempty():
            print("List is empty")
            return
        
        current = self.head
        while current is not None and current.data != d:
            current = current.next
        
        if current is None:
            print('Value {d} not found')
            return
        
        if current == self.tail:
            self.tail.next = newNode
            newNode.prev = self.tail
            self.tail = newNode
        else:
            newNode.next = current.next
            current.next.prev = newNode
            current.next = newNode
            newNode.prev = current
    
    def removedata(self,x):
        if self.isempty():
            print("Nothing to remove")
            return
        if self.head.data == x:
            self.removefirst()
            return
        if self.tail.data == x:
            self.removelast()
            return
        current = self.head
        while current.next is not None and current.data != x:
            current = current.next
    
        if current is None:
            print(f"Value {x} not found")
        else:
            current.prev.next = current.next
            if current.next is not None:
                current.next.prev=current.prev

        
dList=DoublyLinkedList()

dList.insertlast(3)
dList.insertfirst(4)
dList.insertfirst(5)
dList.insertfirst(6)
dList.display()

#dList.removedata(4)
dList.insertafter(20,7)
dList.display()