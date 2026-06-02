class Node:
    def __init__(self,x):
        self.data=x
        self.next=None
        
class SinglyLinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        
    def isempty(self):
        return self.head is None
    
    def insertlast(self,x):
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
    
    def insertfirst(self,x):
        newNode=Node(x)
        if self.isempty():
            self.head=newNode
            self.tail=newNode
        else:
            newNode.next=self.head
            self.head=newNode
            
    def removefirst(self):
        if self.isempty():
            print('Nothing to remove')
        self.head=self.head.next
        

    def removelast(self):
        if self.isempty():
            print('Nothing to move')
            return
        if self.head == self.tail:
            self.head=None
            self.tail=None
            return
        current=self.head
        while current.next is not self.tail:
            current=current.next
        current.next=None
        self.tail=current
    
    def removedata(self,x):
        if self.isempty():
            print('Nothing to remove')
            return
        current = self.head
        prev = None
        while current is not None:
            if current.data == x:
                if prev is None:  
                    self.head = current.next
                else:
                    prev.next = current.next
                if self.head is None:   
                    self.tail = None                    
                elif current == self.tail:  
                    self.tail = prev
                return
            prev = current
            current = current.next
        print('Not found')
    def insertat(self,place,x):
        newNode=Node(x)
        if place <=0 or self.isempty():
            self.insertfirst(x)
            return
        current=self.head
        index=0
        while current is not None and index < place - 1:
            current=current.next
            index+=1
        if current is None or current==self.tail:
            self.insertlast(x)
            return
        newNode.next=current.next
        current.next=newNode
        
    def deletesamedata(self,x):
        if self.isempty():
            print('Nothing to remove')
            return
        while self.head is not None and self.head.data==x:
            self.head=self.head.next
        if self.head is None:
            self.tail=None
            return
        current=self.head
        while current.next is not None:
            if current.next.data==x:
                current.next=current.next.next
            else:
                current=current.next
        self.tail=current
    def clear(self):
        self.head=None
        self.tail=None
    
    def disprec(self,node=None):
        if self.isempty():
            print('Empty')
            return
        if node is None:
            node=self.head
        print(node.data, end=' ')
        if node.next is not None:
            self.disprec(node.next)
sList=SinglyLinkedList()

sList.insertlast(2)
sList.insertlast(3)
#sList.display()

sList.insertfirst(4)
#sList.display()

#sList.removefirst()
#sList.display()

#sList.insertfirst(4)
#sList.insertlast(5)
#sList.insertlast(3)
#sList.insertfirst(6)
#sList.display()

#sList.removelast()
#sList.display()

#sList.removedata(4)
#sList.display()

#sList.insertat(6,9)
#sList.display()

#sList.insertfirst(1)
#sList.insertfirst(10)

#sList.insertfirst(3)
#sList.insertfirst(7)
#sList.insertfirst(8)
#sList.display()

#sList.deletesamedata(3)
#sList.display()

#sList.clear()
#sList.display()

sList.disprec()